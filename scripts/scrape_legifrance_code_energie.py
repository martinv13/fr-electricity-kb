#!/usr/bin/env python3
"""Scrape le sommaire du Code de l'énergie sur Légifrance.

La page est protégée par Cloudflare — le script attend jusqu'à 45s que le
challenge se résolve avant d'extraire le sommaire depuis #conteneurSommaire.

Usage :
    python scripts/scrape_legifrance_code_energie.py [--output PATH]
"""
import argparse
import re
from datetime import date
from pathlib import Path

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

URL = "https://www.legifrance.gouv.fr/codes/id/LEGITEXT000023983208/"
DEFAULT_OUTPUT = "sources/legifrance-code-energie/md/code-energie.md"


def scrape() -> str:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
            ),
            locale="fr-FR",
        )
        ctx.add_init_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )
        page = ctx.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=60_000)

        # Attendre jusqu'à 45s que le challenge Cloudflare se résolve
        for _ in range(45):
            if "énergie" in page.title().lower() or "energie" in page.title().lower():
                break
            page.wait_for_timeout(1_000)

        title = page.title()
        if "énergie" not in title.lower() and "energie" not in title.lower():
            raise RuntimeError(f"Challenge CF non résolu — titre : {title!r}")

        print(f"Page chargée : {title!r}")
        html = page.inner_html("body")
        browser.close()
    return html


def extract_sommaire(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    sommaire = soup.find("div", id="conteneurSommaire")
    if not sommaire:
        raise RuntimeError("Conteneur #conteneurSommaire introuvable")

    lines = [
        "---",
        f"source_url: {URL}",
        f"scraped_date: {date.today()}",
        'notes: "Sommaire complet — Partie législative (L) et réglementaire (R/D)."',
        "---",
        "",
        "# Code de l'énergie — Sommaire",
        "",
    ]

    for el in sommaire.find_all(["h1", "h2", "h3", "h4"],
                                 class_=re.compile(r"fr-text|fr-h")):
        text = re.sub(r"\s+", " ", el.get_text(separator=" ", strip=True)).strip()
        if not text or len(text) < 3:
            continue
        if el.name == "h1":
            lines.append(f"\n## {text}")
        elif el.name == "h2":
            lines.append(f"\n### {text}")
        elif el.name == "h3":
            lines.append(f"\n#### {text}")
        else:
            lines.append(f"- {text}")

    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    print(f"→ Scraping {URL}…")
    html = scrape()

    print("→ Extraction du sommaire…")
    content = extract_sommaire(html)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(content, encoding="utf-8")
    lines = content.count("\n")
    print(f"✓ Sauvegardé : {output} ({lines} lignes, {len(content)} chars)")


if __name__ == "__main__":
    main()
