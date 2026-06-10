#!/usr/bin/env python3
"""Détecte et télécharge les nouvelles versions des Règles de Marché RTE.

Workflow :
  1. Scrape la bibliothèque RTE avec Playwright en filtrant sur
     "Règles de marché en cours de validité" (9 documents).
  2. Extrait titre, description, date/version, URL pour chaque document.
  3. Compare avec les versions stockées dans sources/rte-regles-marche/README.md.
     → Mise à jour uniquement si la version détectée est plus récente.
  4. Pour chaque document à mettre à jour :
       - Télécharge le fichier (PDF ou ZIP, annule et remplace l'ancien)
       - Convertit en markdown via pdf_to_md.py (PDFs uniquement)
       - Met à jour le tableau dans README.md

Usage :
    python scripts/update_rte_regles_marche.py [--dry-run]

Note : RM-4 (services système fréquence) est livré en ZIP — le PDF principal
est extrait automatiquement avant conversion.
"""
import argparse
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

BASE_URL = "https://www.services-rte.com"
BIBLIOTHEQUE_URL = f"{BASE_URL}/fr/la-bibliotheque.html"
FILTER_TEXT = "Règles de marché en cours de validité"

RM_DIR = Path("sources/rte-regles-marche")
PDF_DIR = RM_DIR / "pdf"
MD_DIR = RM_DIR / "md"
README = RM_DIR / "README.md"

# Tous les documents en vigueur : pattern dans le nom de fichier → identifiant local
# L'ordre détermine l'affichage dans le tableau README
DOCUMENTS = [
    dict(pattern=r"REGLES_MECANISME_DE_CAPACITE",
         local="regles-mecanisme-capacite",
         name="Règles mécanisme de capacité",
         is_zip=False),
    dict(pattern=r"RM-?0-DISPOSITIONS",
         local="rm-0-dispositions-generales",
         name="RM 0 — Dispositions générales",
         is_zip=False),
    dict(pattern=r"RM[_-]?1[_-]PROGRAMMATION",
         local="rm-1-programmation",
         name="RM 1 — Dispositif de programmation",
         is_zip=False),
    dict(pattern=r"RM-?2-MECANISME",
         local="rm-2-mecanisme-ajustement",
         name="RM 2 — Mécanisme d'ajustement",
         is_zip=False),
    dict(pattern=r"RM-?3-RESPONSABLE",
         local="rm-3-responsable-equilibre",
         name="RM 3 — Dispositif de responsable d'équilibre",
         is_zip=False),
    dict(pattern=r"RM-?4-SERVICES",
         local="rm-4-services-systeme-frequence",
         name="RM 4 — Services système fréquence",
         is_zip=True),
    dict(pattern=r"RM-?5-NEBCO",
         local="rm-5-nebco",
         name="RM 5 — NEBCO",
         is_zip=False),
    dict(pattern=r"RM-?6-IMPORT",
         local="rm-6-import-export",
         name="RM 6 — Importations et exportations",
         is_zip=False),
    dict(pattern=r"R[RP]RC|Règles_RR-RC",
         local="rm-rr-rc",
         name="RM — Réserves Rapide et Complémentaire",
         is_zip=False),
]


@dataclass
class RMDoc:
    filename: str
    url: str
    title: str
    preview: str
    local: str
    name: str
    is_zip: bool
    label: str


def extract_label(filename: str, preview: str) -> str:
    """Extrait un label version depuis le nom de fichier, avec fallback sur preview."""
    # Pattern : NOM-Vxx-YYYYMMDD
    m = re.search(r"[_-](V\d+)[_-](\d{8})", filename, re.IGNORECASE)
    if m:
        v, d = m.group(1).upper(), m.group(2)
        return f"{v} — {d[:4]}-{d[4:6]}-{d[6:]}"
    # Pattern : NOM-YYYYMMDD.Vx
    m = re.search(r"(\d{8})\.(V\d+)", filename, re.IGNORECASE)
    if m:
        d, v = m.group(1), m.group(2).upper()
        return f"{v} — {d[:4]}-{d[4:6]}-{d[6:]}"
    # Pattern : YYYY-MM-DD_NOM (date dans le préfixe)
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", filename)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    # Fallback : date dans la description preview (ex. "01 avril 2026")
    MONTHS = {"janvier":"01","février":"02","mars":"03","avril":"04","mai":"05",
               "juin":"06","juillet":"07","août":"08","septembre":"09",
               "octobre":"10","novembre":"11","décembre":"12"}
    m = re.search(r"(\d{1,2})\s+(janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)\s+(\d{4})", preview, re.IGNORECASE)
    if m:
        return f"{m.group(3)}-{MONTHS.get(m.group(2).lower(),'??')}-{m.group(1).zfill(2)}"
    return filename[:40]


def scrape_bibliotheque() -> list[RMDoc]:
    """Scrape la bibliothèque RTE et retourne les 9 RM en vigueur."""
    docs = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                       "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
        )
        page.goto(BIBLIOTHEQUE_URL, wait_until="networkidle", timeout=90_000)
        page.wait_for_selector("div.c-docutheque__document-name", timeout=30_000)

        page.evaluate(f"""() => {{
            const sp = Array.from(document.querySelectorAll('span'));
            const cb = sp.find(s => s.textContent.trim() === '{FILTER_TEXT}');
            if (cb) cb.click();
        }}""")

        page.wait_for_function(
            "() => document.querySelectorAll('a[href*=\"documentsLibrary\"]').length > 0",
            timeout=15_000,
        )
        page.wait_for_timeout(1_500)

        html = page.inner_html("body")
        browser.close()

    soup = BeautifulSoup(html, "html.parser")
    for row in soup.find_all("div", attrs={"ng-repeat": lambda v: v and "documents.data" in v}):
        dl = row.find("a", href=lambda h: h and "documentsLibrary" in h)
        if not dl:
            continue

        href = dl["href"]
        url = BASE_URL + href if href.startswith("/") else href
        filename = href.split("/")[-1]

        # Trouver la config du document
        doc_cfg = next(
            (d for d in DOCUMENTS if re.search(d["pattern"], filename, re.IGNORECASE)),
            None,
        )
        if doc_cfg is None:
            print(f"  ⚠ document non reconnu : {filename[:60]}", file=sys.stderr)
            continue

        title_el = row.find("div", class_="c-docutheque__document-name")
        preview_el = row.find("div", class_="c-docutheque__document-preview")
        title = title_el.get_text(strip=True) if title_el else filename
        preview = preview_el.get_text(strip=True) if preview_el else ""

        label = extract_label(filename, preview)
        docs.append(RMDoc(
            filename=filename, url=url, title=title, preview=preview,
            local=doc_cfg["local"], name=doc_cfg["name"],
            is_zip=doc_cfg["is_zip"], label=label,
        ))

    return docs


def stored_versions() -> dict[str, str]:
    """Retourne {local: label} depuis le tableau du README."""
    if not README.exists():
        return {}
    text = README.read_text(encoding="utf-8")
    result = {}
    for doc in DOCUMENTS:
        m = re.search(
            r"\|\s*`" + re.escape(doc["local"]) + r"`\s*\|[^|]+\|\s*([^|\n]+?)\s*\|",
            text,
        )
        if m:
            result[doc["local"]] = m.group(1).strip()
    return result


def is_newer(new_label: str, old_label: str) -> bool:
    """True si new_label représente une version plus récente que old_label."""
    def key(s: str):
        # Extraire (date YYYY-MM-DD, numéro de version)
        m = re.match(r"(?:V(\d+)\s*[—-]\s*)?(\d{4}-\d{2}-\d{2})", s.strip())
        if m:
            return (m.group(2) or "", int(m.group(1) or 0))
        m = re.match(r"V(\d+)", s.strip())
        if m:
            return ("", int(m.group(1)))
        # Date seule
        m = re.match(r"(\d{4}-\d{2}-\d{2})", s.strip())
        if m:
            return (m.group(1), 0)
        return ("", 0)

    return key(new_label) > key(old_label)


def update_readme_version(local: str, new_label: str) -> None:
    text = README.read_text(encoding="utf-8")
    pattern = r"(\|\s*`" + re.escape(local) + r"`\s*\|[^|]+\|\s*)[^|\n]+?(\s*\|)"
    new_text = re.sub(pattern, r"\g<1>" + new_label + r"\g<2>", text)
    if new_text != text:
        README.write_text(new_text, encoding="utf-8")
        print(f"  README mis à jour : {local} → {new_label}")


def download_and_convert(doc: RMDoc, dry_run: bool) -> bool:
    import tempfile
    import zipfile

    pdf_path = PDF_DIR / f"{doc.local}.pdf"
    md_path = MD_DIR / f"{doc.local}.md"

    if dry_run:
        if doc.is_zip:
            print(f"  [dry-run] curl → <tmp>.zip → extraire PDF → {pdf_path}")
        else:
            print(f"  [dry-run] curl → {pdf_path}")
        print(f"  [dry-run] pdf_to_md_mistral.py → {md_path}")
        return True

    if doc.is_zip:
        # Télécharger le ZIP dans un fichier temporaire, extraire le PDF principal
        with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tmp:
            tmp_path = Path(tmp.name)

        r = subprocess.run(["curl", "-sL", "-o", str(tmp_path), doc.url], capture_output=True)
        if r.returncode != 0:
            print(f"  ERREUR curl : {r.stderr.decode()}", file=sys.stderr)
            return False

        try:
            with zipfile.ZipFile(tmp_path) as zf:
                pdfs = [n for n in zf.namelist() if n.lower().endswith(".pdf")]
                if not pdfs:
                    print(f"  ERREUR : aucun PDF dans le ZIP ({zf.namelist()})", file=sys.stderr)
                    return False
                # Prendre le plus gros PDF (le document principal)
                pdfs.sort(key=lambda n: zf.getinfo(n).file_size, reverse=True)
                main_pdf = pdfs[0]
                print(f"  ZIP : {len(pdfs)} PDF(s) — extraction de {main_pdf}")
                pdf_path.write_bytes(zf.read(main_pdf))
        except zipfile.BadZipFile as e:
            print(f"  ERREUR ZIP : {e}", file=sys.stderr)
            return False
        finally:
            tmp_path.unlink(missing_ok=True)
    else:
        r = subprocess.run(["curl", "-sL", "-o", str(pdf_path), doc.url], capture_output=True)
        if r.returncode != 0:
            print(f"  ERREUR curl : {r.stderr.decode()}", file=sys.stderr)
            return False

    size = pdf_path.stat().st_size
    if size < 5_000:
        print(f"  ERREUR : PDF trop petit ({size} o)", file=sys.stderr)
        return False
    print(f"  PDF prêt ({size // 1024} ko)")

    r = subprocess.run(
        [sys.executable, "scripts/pdf_to_md_mistral.py", str(pdf_path), str(md_path)],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        print(f"  ERREUR conversion : {r.stderr}", file=sys.stderr)
        return False
    print(f"  Converti en markdown (Mistral OCR + post-traitement)")

    update_readme_version(doc.local, doc.label)
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    print(f"→ Scraping bibliothèque RTE (filtre : \"{FILTER_TEXT}\")…")
    docs = scrape_bibliotheque()
    print(f"  {len(docs)} documents trouvés")

    stored = stored_versions()

    col = "{:<38} {:<28} {:<28} {}"
    print(f"\n{col.format('Document', 'Détecté', 'Stocké', 'Action')}")
    print("-" * 108)

    updates: list[RMDoc] = []
    for doc_cfg in DOCUMENTS:
        local = doc_cfg["local"]
        doc = next((d for d in docs if d.local == local), None)
        stored_label = stored.get(local, "—")

        if doc is None:
            print(col.format(f"  {local}", "⚠ non trouvé", stored_label, "vérifier manuellement"))
            continue

        zip_note = " [ZIP]" if doc.is_zip else ""
        if doc.label == stored_label:
            action = "✓ à jour"
        elif stored_label == "—" or is_newer(doc.label, stored_label):
            action = f"↑ MISE À JOUR{zip_note}"
            updates.append(doc)
        else:
            action = f"← plus ancien (conserver {stored_label})"

        print(col.format(f"  {local}", doc.label, stored_label, action))

    if not updates:
        print("\n✓ Toutes les versions sont à jour.")
        return

    print(f"\n{len(updates)} document(s) à mettre à jour :")
    for doc in updates:
        print(f"\n--- {doc.name} ---")
        ok = download_and_convert(doc, args.dry_run)
        if ok and not args.dry_run:
            print(f"  ✓ {doc.local} → {doc.label}")

    if not args.dry_run:
        print("\n→ Ré-indexation QMD…")
        subprocess.run(["qmd", "update", "-c", "sources"], check=False)

    print("\nÉtapes suivantes :")
    print("  git diff sources/rte-regles-marche/")
    print("  Mettre à jour docs/sources/rte-regles-marche.md si nécessaire")
    print("  git add sources/rte-regles-marche/ docs/sources/rte-regles-marche.md && git commit")


if __name__ == "__main__":
    main()
