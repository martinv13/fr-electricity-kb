#!/usr/bin/env python3
"""Scrape a dynamic (JS) page with Playwright and save as markdown.

Usage:
    uv run python scripts/scrape_with_playwright.py <url> <output.md> [notes]
"""
import sys
from datetime import date
from playwright.sync_api import sync_playwright
from markdownify import markdownify


def scrape(url: str, output: str, notes: str = "") -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url, wait_until="networkidle", timeout=60_000)
        html = page.inner_html("body")
        browser.close()

    md = markdownify(
        html,
        heading_style="ATX",
        strip=["script", "style", "nav", "footer", "header", "aside"],
    )

    # Collapse excessive blank lines
    import re
    md = re.sub(r"\n{3,}", "\n\n", md).strip()

    frontmatter = (
        f"---\n"
        f"source_url: {url}\n"
        f"scraped_date: {date.today()}\n"
        f'notes: "{notes}"\n'
        f"---\n\n"
    )
    with open(output, "w", encoding="utf-8") as f:
        f.write(frontmatter + md + "\n")
    print(f"✓ Scrappé : {url} → {output}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: scrape_with_playwright.py <url> <output.md> [notes]")
        sys.exit(1)
    scrape(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
