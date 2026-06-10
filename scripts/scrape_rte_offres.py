#!/usr/bin/env python3
"""
Scrape les offres de service RTE (services-rte.com).

Génère :
  - sources/rte-offres-service/md/offres-de-service.md  : page d'index (tuiles)
  - sources/rte-offres-service/md/<slug>.md             : contenu de chaque sous-page

Stratégie de mise à jour :
  - Nouvelle page (absent de md/)          → scraper
  - Page existante dans le périmètre KB    → re-scraper
  - Page existante hors périmètre KB       → ignorer

Le périmètre KB est défini par les fiches docs/sources/rte-offres-service/*.md
(champ « Fichier local »). Toute page présente dans ce répertoire est en périmètre.

Usage : uv run python scripts/scrape_rte_offres.py [--dry-run]
"""

import argparse
import asyncio
import re
import sys
from datetime import date
from pathlib import Path

from markdownify import markdownify as md
from playwright.async_api import async_playwright

BASE_URL = "https://www.services-rte.com/fr/decouvrez-nos-offres-de-service.html"
BASE_DOMAIN = "https://www.services-rte.com"
TILE_SELECTOR = "a.c-tile__title"
CONTENT_SELECTOR = "div.c-editorial-page__content"
SCRAPED_DIR = Path("sources/rte-offres-service/md")
INDEX_FILE = SCRAPED_DIR / "offres-de-service.md"
DOCS_RTE_DIR = Path("docs/sources/rte-offres-service")


def get_in_scope_md_files() -> set[str]:
    """Retourne les noms de fichiers md/ référencés dans les fiches docs/sources/rte-offres-service/."""
    in_scope: set[str] = set()
    for fiche in DOCS_RTE_DIR.glob("*.md"):
        if fiche.name == "index.md":
            continue
        content = fiche.read_text(encoding="utf-8")
        for m in re.finditer(r"sources/rte-offres-service/md/([^\s`\)]+\.md)", content):
            in_scope.add(m.group(1))
    return in_scope


def to_slug(url: str) -> str:
    name = url.rstrip("/").split("/")[-1]
    name = re.sub(r"\.html?$", "", name)
    return name or "index"


def frontmatter(url: str, scraped_date: str) -> str:
    return f"---\nsource_url: {url}\nscraped_date: {scraped_date}\nnotes: \"\"\n---\n\n"


async def scrape(dry_run: bool) -> None:
    today = date.today().isoformat()
    in_scope = get_in_scope_md_files()
    print(f"Périmètre KB : {len(in_scope)} fichier(s) référencé(s) dans docs/sources/rte-offres-service/")

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(locale="fr-FR")

        # --- Page principale : extraction des tuiles ---
        page = await context.new_page()
        print(f"→ {BASE_URL}")
        await page.goto(BASE_URL, wait_until="networkidle")
        await page.wait_for_selector(TILE_SELECTOR, timeout=15_000)

        tiles = await page.query_selector_all(TILE_SELECTOR)
        entries = []
        for tile in tiles:
            href = await tile.get_attribute("href") or ""
            if not href:
                continue
            # Construire l'URL absolue depuis le href relatif
            url = BASE_DOMAIN + href if href.startswith("/") else href
            title = (await tile.get_attribute("title") or await tile.inner_text()).strip()
            entries.append({"url": url, "title": title})

        print(f"  {len(entries)} tuiles trouvées")

        if not entries:
            print("Aucune tuile trouvée — vérifier le sélecteur.", file=sys.stderr)
            await browser.close()
            sys.exit(1)

        # --- Index ---
        index_lines = [
            frontmatter(BASE_URL, today),
            "# Offres de service RTE\n",
        ]
        for e in entries:
            slug = to_slug(e["url"])
            title = e["title"] or slug
            index_lines.append(f"- [{title}]({slug}.md)")

        if not dry_run:
            SCRAPED_DIR.mkdir(parents=True, exist_ok=True)
            INDEX_FILE.write_text("\n".join(index_lines) + "\n", encoding="utf-8")
            print(f"  ✓ {INDEX_FILE}")
        else:
            print(f"  [dry-run] {INDEX_FILE}")
            print("\n".join(index_lines[:10]))

        # --- Sous-pages ---
        skipped = 0
        for e in entries:
            slug = to_slug(e["url"])
            out_file = SCRAPED_DIR / f"{slug}.md"

            # Ignorer les pages existantes hors périmètre KB
            if out_file.exists() and out_file.name not in in_scope:
                print(f"  → skip hors périmètre : {out_file.name}")
                skipped += 1
                continue

            reason = "nouveau" if not out_file.exists() else "périmètre"
            subpage = await context.new_page()
            print(f"→ [{reason}] {e['url']}")
            await subpage.goto(e["url"], wait_until="networkidle")

            content_el = await subpage.query_selector(CONTENT_SELECTOR)
            if content_el:
                html = await content_el.inner_html()
                content_md = md(
                    html,
                    heading_style="ATX",
                    bullets="-",
                    strip=["script", "style", "svg"],
                ).strip()
            else:
                content_md = f"_Sélecteur `{CONTENT_SELECTOR}` non trouvé sur cette page._"
                print(f"  ⚠ contenu introuvable")

            title_heading = f"# {e['title']}\n\n" if e["title"] else ""
            body = frontmatter(e["url"], today) + title_heading + content_md + "\n"

            if not dry_run:
                out_file.write_text(body, encoding="utf-8")
                print(f"  ✓ {out_file}")
            else:
                print(f"  [dry-run] {out_file}")

            await subpage.close()

        print(f"\n  {len(entries) - skipped} page(s) scrapée(s), {skipped} ignorée(s) (hors périmètre)")
        await browser.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Affiche sans écrire")
    args = parser.parse_args()
    asyncio.run(scrape(args.dry_run))


if __name__ == "__main__":
    main()
