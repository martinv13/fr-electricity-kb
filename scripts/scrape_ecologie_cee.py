#!/usr/bin/env python3
"""
Scrape la page du dispositif CEE (ecologie.gouv.fr).

Génère : sources/ecologie-gouv/md/cee.md

Page statique — pas besoin de Playwright.

Usage : uv run python scripts/scrape_ecologie_cee.py [--dry-run]
"""

import argparse
from datetime import date
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify

URL = "https://www.ecologie.gouv.fr/politiques-publiques/dispositif-certificats-deconomies-denergie"
OUT = Path("sources/ecologie-gouv/md/cee.md")


def scrape() -> str:
    r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")
    main = soup.select_one("main")
    if not main:
        raise RuntimeError("Sélecteur <main> introuvable")

    for tag in main.select(
        "nav, footer, script, style, "
        ".fr-breadcrumb, .fr-sidemenu, .fr-skiplinks, "
        ".fr-share, .fr-follow, "
        "[class*=share], [class*=social], [class*=skip]"
    ):
        tag.decompose()

    text = markdownify(
        str(main), heading_style="ATX", bullets="-", strip=["script", "style", "svg"]
    ).strip()

    # Supprimer le chrome d'en-tête (thème, boutons de partage…) avant le titre
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("# Dispositif")), 0)
    body = "\n".join(lines[start:])

    frontmatter = (
        f"---\n"
        f"source_url: {URL}\n"
        f"scraped_date: {date.today().isoformat()}\n"
        f'notes: ""\n'
        f"---\n\n"
    )
    return frontmatter + body + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Affiche sans écrire")
    args = parser.parse_args()

    content = scrape()
    lines = content.count("\n")
    chars = len(content)

    if args.dry_run:
        print(f"[dry-run] {OUT} — {chars} chars, {lines} lignes")
        print(content[:500])
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(content, encoding="utf-8")
        print(f"✓ {OUT} — {chars} chars, {lines} lignes")


if __name__ == "__main__":
    main()
