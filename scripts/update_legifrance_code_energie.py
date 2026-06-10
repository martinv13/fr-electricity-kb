#!/usr/bin/env python3
"""Traite le Code de l'énergie : conversion PDF et extraction des sections pertinentes.

Workflow :
  1. Convertit pdf/code-energie.pdf → md/code-energie-full.md (via pdf_to_md.py)
  2. Lit md/code-energie.md (sommaire) pour identifier les plages d'articles pertinentes
  3. Extrait les articles concernés depuis le texte intégral
  4. Sauvegarde chaque section dans md/extraits/<id>.md
  5. Affiche les différences avec les extraits précédents

Pré-requis : pdf/code-energie.pdf doit être téléchargé manuellement depuis
  https://www.legifrance.gouv.fr/codes/id/LEGITEXT000023983208/

Usage :
    python scripts/update_legifrance_code_energie.py [--skip-convert]
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path("sources/legifrance-code-energie")
PDF_PATH = BASE_DIR / "pdf" / "code-energie.pdf"
FULL_MD = BASE_DIR / "md" / "code-energie-full.md"
EXTRAITS_DIR = BASE_DIR / "md" / "extraits"
SOMMAIRE_MD = BASE_DIR / "md" / "code-energie.md"

# Sections pertinentes pour la KB : (id, titre_court, mots_clés_ou_plage)
# Chaque entrée correspond à un fichier dans md/extraits/
SECTIONS = [
    dict(id="l123-effacement",
         title="L123 — Effacement de consommation",
         keywords=["L123-"]),
    dict(id="l221-cee",
         title="L221-L222 — Certificats d'économies d'énergie",
         keywords=["L221-", "L222-"]),
    dict(id="l316-meca-capacite",
         title="L316 — Mécanisme de capacité",
         keywords=["L316-"]),
    dict(id="l331-l338-fourniture",
         title="L331-L338 — Commercialisation et fourniture d'électricité",
         keywords=["L331-", "L332-", "L333-", "L334-", "L335-", "L336-", "L337-", "L338-"]),
    dict(id="r316-meca-capacite",
         title="R316 — Mécanisme de capacité (partie réglementaire)",
         keywords=["R316-"]),
    dict(id="r331-fourniture",
         title="R331-D332 — Fourniture (partie réglementaire)",
         keywords=["R331-", "D331-", "R332-", "D332-"]),
]


def convert_pdf(skip: bool) -> None:
    if skip:
        if not FULL_MD.exists():
            print("ERREUR : --skip-convert mais md/code-energie-full.md absent.", file=sys.stderr)
            sys.exit(1)
        print(f"→ Conversion ignorée (--skip-convert), utilisation de {FULL_MD}")
        return

    if not PDF_PATH.exists():
        print(f"""
ERREUR : PDF absent — {PDF_PATH}

Télécharger manuellement depuis un navigateur :
  https://www.legifrance.gouv.fr/codes/id/LEGITEXT000023983208/
  → cliquer « Télécharger le code (PDF – 2,5 Mo) »
  → sauvegarder sous : {PDF_PATH}
""", file=sys.stderr)
        sys.exit(1)

    print(f"→ Conversion PDF → markdown ({PDF_PATH.stat().st_size // 1024} Ko)…")
    FULL_MD.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(
        [sys.executable, "scripts/pdf_to_md.py", str(PDF_PATH), str(FULL_MD)],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        print(f"ERREUR conversion : {r.stderr}", file=sys.stderr)
        sys.exit(1)
    print(f"  ✓ {FULL_MD} ({FULL_MD.stat().st_size // 1024} Ko)")


def split_articles(text: str) -> dict[str, str]:
    """Découpe le markdown en blocs par article.

    Retourne {article_id: contenu} où article_id est de la forme "L316-1".
    Reconnaît les patterns : "Article L316-1", "**Article L316-1**",
    "## Article L316-1", etc.
    """
    # Pattern : début d'un article (robuste face aux variations de mise en forme PDF)
    # Formats rencontrés : "## **Article L100-1 A**", "**Article L316-1**", "Article L331-1"
    article_re = re.compile(
        r"(?:^|\n)(?:#{1,4}\s+)?(?:\*{0,2})\s*Article\s+([LRD]\d+(?:-\d+(?:\s[A-Z])?)*)\*{0,2}",
        re.IGNORECASE,
    )

    articles = {}
    positions = [(m.group(1).strip().replace(" ", "-"), m.start()) for m in article_re.finditer(text)]

    for i, (art_id, start) in enumerate(positions):
        end = positions[i + 1][1] if i + 1 < len(positions) else len(text)
        articles[art_id] = text[start:end].strip()

    return articles


def extract_section(articles: dict[str, str], keywords: list[str]) -> str:
    """Extrait les articles dont l'ID commence par l'un des préfixes keywords."""
    matching = {
        art_id: content
        for art_id, content in articles.items()
        if any(art_id.startswith(kw.rstrip("-")) for kw in keywords)
    }
    if not matching:
        return ""
    # Trier par numéro d'article
    def sort_key(art_id: str):
        m = re.match(r"([LRD])(\d+)-?(\d*)", art_id)
        return (m.group(1), int(m.group(2)), int(m.group(3) or 0)) if m else (art_id,)

    sorted_arts = sorted(matching.items(), key=lambda x: sort_key(x[0]))
    return "\n\n---\n\n".join(f"### Article {art_id}\n\n{content}" for art_id, content in sorted_arts)


def write_extrait(section: dict, content: str, date_str: str) -> Path:
    EXTRAITS_DIR.mkdir(parents=True, exist_ok=True)
    path = EXTRAITS_DIR / f"{section['id']}.md"
    header = (
        f"---\ngenerated_from: code-energie-full.md\ndate: {date_str}\n---\n\n"
        f"# {section['title']}\n\n"
    )
    path.write_text(header + content, encoding="utf-8")
    return path


def diff_extrait(path: Path, new_content: str) -> list[str]:
    """Retourne les lignes modifiées (diff simplifié : articles ajoutés/supprimés)."""
    if not path.exists():
        return ["[nouveau fichier]"]

    old_arts = set(re.findall(r"### Article ([LRD]\d+[^\n]*)", path.read_text()))
    new_arts = set(re.findall(r"### Article ([LRD]\d+[^\n]*)", new_content))

    changes = []
    for a in sorted(new_arts - old_arts):
        changes.append(f"  + Article {a} (ajouté)")
    for a in sorted(old_arts - new_arts):
        changes.append(f"  - Article {a} (supprimé)")
    return changes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-convert", action="store_true",
                        help="Utiliser le markdown déjà converti (ignorer le PDF)")
    args = parser.parse_args()

    convert_pdf(args.skip_convert)

    print("→ Lecture du texte intégral…")
    full_text = FULL_MD.read_text(encoding="utf-8")
    print(f"  {len(full_text):,} chars")

    print("→ Découpage par article…")
    articles = split_articles(full_text)
    print(f"  {len(articles)} articles trouvés")

    if not articles:
        print("  ⚠ Aucun article trouvé — vérifier le format du PDF converti.")
        print("  Exemple de début du fichier converti :")
        print(full_text[:500])
        sys.exit(1)

    # Extraire la date depuis le sommaire
    sommaire_text = SOMMAIRE_MD.read_text(encoding="utf-8") if SOMMAIRE_MD.exists() else ""
    date_m = re.search(r"scraped_date:\s*(\S+)", sommaire_text)
    date_str = date_m.group(1) if date_m else "unknown"

    print(f"\n→ Extraction des {len(SECTIONS)} sections pertinentes…")
    all_changes = {}
    for sec in SECTIONS:
        content = extract_section(articles, sec["keywords"])
        art_count = len(re.findall(r"### Article", content))

        path = EXTRAITS_DIR / f"{sec['id']}.md"
        changes = diff_extrait(path, content)
        all_changes[sec["id"]] = changes

        if content:
            write_extrait(sec, content, date_str)
            status = "modifié" if changes else "inchangé"
            print(f"  {sec['id']:40s} {art_count:3d} articles  [{status}]")
        else:
            print(f"  {sec['id']:40s}   0 articles  [⚠ vide — articles non trouvés]")

    # Rapport des modifications
    modifications = {sid: changes for sid, changes in all_changes.items() if changes}
    if modifications:
        print("\n⚠ Modifications détectées :")
        for sid, changes in modifications.items():
            print(f"  {sid} :")
            for c in changes:
                print(f"    {c}")
        print("\nActions recommandées :")
        print("  Vérifier docs/sources/legifrance-code-energie.md")
        print("  Mettre à jour les articles KB concernés via /update-kb")
    else:
        print("\n✓ Aucune modification de structure.")

    # Ré-indexer QMD
    print("\n→ Ré-indexation QMD…")
    subprocess.run(["qmd", "update", "-c", "sources"], check=False)

    print("\nÉtapes suivantes :")
    print("  git diff sources/legifrance-code-energie/")
    print("  git add sources/legifrance-code-energie/ && git commit -m '...'")


if __name__ == "__main__":
    main()
