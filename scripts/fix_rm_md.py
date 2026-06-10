#!/usr/bin/env python3
"""
Post-processing for Mistral OCR-converted Règles de Marché markdown files.

Passes (applied in order):
  1. Stray page numbers left in content by Mistral OCR → removed
  2. SOMMAIRE: blank line added between consecutive entries (renders as separate paragraphs)
  3. Heading levels inferred from numbering dots (1 dot → #, 2 → ##, …)

Usage:
  uv run python scripts/fix_rm_md.py               # all files → test/
  uv run python scripts/fix_rm_md.py rm-1-programmation.md
"""

import re
import sys
from pathlib import Path

SOURCE_DIR = Path("sources/rte-regles-marche/md")
TEST_DIR = SOURCE_DIR / "test"

# ---------------------------------------------------------------------------
# Pass 1 – remove stray page numbers from Mistral OCR output
# ---------------------------------------------------------------------------

_PAGE_MARKER_RE = re.compile(r"^<!-- page \d+ -->$")


def fix_mistral_artifacts(text: str) -> str:
    """Remove isolated page numbers adjacent to <!-- page N --> markers.

    Mistral OCR's extract_footer removes most header/footer content, but
    page numbers embedded at the bottom of content blocks leak through.
    """
    lines = text.split("\n")
    result: list[str] = []
    n = len(lines)
    for i, line in enumerate(lines):
        if re.match(r"^\d+$", line):
            prev_marker = any(
                _PAGE_MARKER_RE.match(lines[j])
                for j in range(max(0, i - 2), i)
                if lines[j].strip()
            )
            next_marker = any(
                _PAGE_MARKER_RE.match(lines[j])
                for j in range(i + 1, min(n, i + 3))
                if lines[j].strip()
            )
            if prev_marker or next_marker:
                continue
        result.append(line)
    return "\n".join(result)


# ---------------------------------------------------------------------------
# Pass 2 – SOMMAIRE spacing
# ---------------------------------------------------------------------------

_TOC_ENTRY_RE = re.compile(r"^(?:- |\d+\.)")


def fix_toc_spacing(text: str) -> str:
    """Add a blank line between consecutive TOC entries in the SOMMAIRE section."""
    lines = text.split("\n")
    result: list[str] = []
    in_toc = False

    for i, line in enumerate(lines):
        if re.match(r"^#{1,6}\s+SOMMAIRE\s*$", line):
            in_toc = True
        elif re.match(r"^#{1,6}\s+", line) and in_toc:
            in_toc = False

        result.append(line)

        if in_toc and _TOC_ENTRY_RE.match(line):
            next_line = lines[i + 1] if i + 1 < len(lines) else ""
            if _TOC_ENTRY_RE.match(next_line):
                result.append("")

    return "\n".join(result)


# ---------------------------------------------------------------------------
# Pass 3 – heading levels
# ---------------------------------------------------------------------------

# Matches headings like "## 0.A.1. Title" or "## 0.FT Title" (any depth)
_NUMBERED_HDR = re.compile(r"^(#{1,})\s+(\d+\.(?:[A-Za-z0-9]+\.?)*)(\s+.*)?$")


def fix_heading_levels(text: str) -> str:
    """Re-assign heading levels based on dot count in the section number.

    Convention: number of dots = heading level (e.g. "0." → #, "0.A." → ##).
    Non-numbered headings (SOMMAIRE, cover titles) → h1.
    """
    out = []
    for line in text.split("\n"):
        m = _NUMBERED_HDR.match(line)
        if m:
            number = m.group(2)
            rest = (m.group(3) or "").rstrip()
            level = min(6, max(1, number.count(".")))
            out.append(f"{'#' * level} {number}{rest}")
        elif re.match(r"^#{1,}\s+", line):
            out.append(re.sub(r"^#{1,}", "#", line))
        else:
            out.append(line)
    return "\n".join(out)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def process(path: Path, out_dir: Path) -> None:
    text = path.read_text(encoding="utf-8")
    text = fix_mistral_artifacts(text)
    text = fix_toc_spacing(text)
    text = fix_heading_levels(text)
    text = re.sub(r"[ \t]+$", "", text, flags=re.MULTILINE)
    text = text.rstrip("\n") + "\n"
    out = out_dir / path.name
    out.write_text(text, encoding="utf-8")
    print(f"  {path.name} → {out}")


def main() -> None:
    args = sys.argv[1:]
    inplace = "--inplace" in args
    args = [a for a in args if a != "--inplace"]

    if inplace:
        out_dir_fn = lambda p: p.parent
    else:
        TEST_DIR.mkdir(exist_ok=True)
        out_dir_fn = lambda p: TEST_DIR

    targets = [Path(a) for a in args] if args else sorted(SOURCE_DIR.glob("*.md"))
    for p in targets:
        process(p, out_dir_fn(p))


if __name__ == "__main__":
    main()
