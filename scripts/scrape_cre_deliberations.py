#!/usr/bin/env python3
"""Scrape le catalogue des délibérations CRE (page 1).

Cloudflare bloque la navigation Playwright vers les pages 2+.
La page 1 (25 entrées) couvre en général 6-8 semaines, ce qui est
suffisant pour une cadence de mise à jour mensuelle.

Extrait titre, numéro, date, type, énergie et URL de chaque délibération.
Sauvegarde en markdown structuré dans sources/cre-deliberations/md/deliberations.md.

Usage:
    python scripts/scrape_cre_deliberations.py [--output PATH]
"""
import argparse
import re
from datetime import date, datetime
from pathlib import Path

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

CATALOGUE_URL = "https://www.cre.fr/documents/deliberations"
DEFAULT_OUTPUT = "sources/cre-deliberations/md/deliberations.md"


def parse_date(date_str: str) -> date | None:
    m = re.search(r"(\d{2}/\d{2}/\d{4})", date_str)
    if not m:
        return None
    try:
        return datetime.strptime(m.group(1), "%d/%m/%Y").date()
    except ValueError:
        return None


def parse_entries(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    base = "https://www.cre.fr"
    entries = []

    for li in soup.select("li:has(h3 a)"):
        a = li.find("h3").find("a")
        title = a.get_text(strip=True)
        href = a.get("href", "")
        url = base + href if href.startswith("/") else href

        desc_p = li.find("p")
        description = desc_p.get_text(strip=True) if desc_p else ""

        text = li.get_text("\n", strip=True)

        type_d = ""
        for t in ["Décision", "Approbation", "Avis", "Communication",
                  "Proposition", "Vérification", "Orientation", "Modification", "Application"]:
            if t in text:
                type_d = t
                break

        if "Électricité" in text and "Gaz" in text:
            energie = "Électricité, Gaz"
        elif "Électricité" in text:
            energie = "Électricité"
        elif "Gaz" in text:
            energie = "Gaz"
        else:
            energie = ""

        numero_m = re.search(r"N°(\d{4}-\d+)", text)
        numero = numero_m.group(0) if numero_m else ""

        dates = re.findall(r"\d{2}/\d{2}/\d{4}", text)
        doc_date_str = dates[0] if dates else ""
        pub_date_str = dates[1] if len(dates) > 1 else ""

        entries.append({
            "title": title,
            "url": url,
            "numero": numero,
            "type": type_d,
            "energie": energie,
            "doc_date": parse_date(doc_date_str),
            "doc_date_str": doc_date_str,
            "pub_date_str": pub_date_str,
            "description": description,
        })

    return entries


def entries_to_markdown(entries: list[dict], scraped_date: date) -> str:
    oldest = min((e["doc_date"] for e in entries if e["doc_date"]), default=None)
    lines = [
        "---",
        f"source_url: {CATALOGUE_URL}",
        f"scraped_date: {scraped_date}",
        f'notes: "Page 1 ({len(entries)} entrées). Plus ancienne : {oldest}. '
        f'Cloudflare bloque la pagination — page 1 couvre ~6-8 semaines."',
        "---",
        "",
        "# CRE — Catalogue des délibérations",
        "",
        f"_{len(entries)} délibérations — scraping du {scraped_date}_",
        f"_Plus ancienne entrée : {oldest}_",
        "",
    ]
    for e in entries:
        lines.append(f"## {e['numero']} — {e['title']}")
        lines.append("")
        meta = []
        if e["type"]:
            meta.append(f"**Type :** {e['type']}")
        if e["energie"]:
            meta.append(f"**Énergie :** {e['energie']}")
        if e["doc_date_str"]:
            meta.append(f"**Date :** {e['doc_date_str']}")
        if e["pub_date_str"]:
            meta.append(f"**Mise en ligne :** {e['pub_date_str']}")
        if meta:
            lines.append("  ".join(meta))
            lines.append("")
        if e["description"]:
            lines.append(e["description"])
            lines.append("")
        lines.append(f"[Voir la délibération]({e['url']})")
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"→ Scraping catalogue CRE délibérations (page 1)…")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(
            user_agent=(
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
            )
        )
        page.goto(CATALOGUE_URL, wait_until="networkidle", timeout=90_000)

        try:
            btn = page.locator(".orejime-Notice-actions button").first
            if btn.count():
                btn.click(timeout=5_000)
                page.wait_for_selector(".orejime-NoticeOverlay", state="hidden", timeout=5_000)
        except Exception:
            pass

        html = page.inner_html("body")
        browser.close()

    entries = parse_entries(html)
    print(f"  {len(entries)} entrées extraites.")

    if not entries:
        print("ERREUR : aucune entrée — page mal chargée ?")
        return 1

    oldest = min((e["doc_date"] for e in entries if e["doc_date"]), default=None)
    newest = max((e["doc_date"] for e in entries if e["doc_date"]), default=None)
    print(f"  Période couverte : {oldest} → {newest}")

    md = entries_to_markdown(entries, date.today())
    output_path.write_text(md, encoding="utf-8")
    print(f"✓ Sauvegardé : {output_path}")
    return 0


if __name__ == "__main__":
    exit(main())
