#!/usr/bin/env python3
"""
Convertit un PDF en markdown via l'API Mistral OCR.

Usage :
  uv run python scripts/pdf_to_md_mistral.py input.pdf output.md

Prérequis :
  uv add mistralai
  MISTRAL_API_KEY=sk-... dans .env ou dans l'environnement shell

Le fichier PDF est uploadé, converti, puis supprimé des serveurs Mistral.
"""

import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fix_rm_md import fix_mistral_artifacts, fix_toc_spacing, fix_heading_levels


def _load_dotenv() -> None:
    """Charge .env à la racine du projet dans os.environ (sans dépendance externe)."""
    env_path = Path(__file__).parent.parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        # Ne pas écraser une variable déjà définie dans le shell
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def convert(input_path: str, output_path: str) -> None:
    _load_dotenv()

    api_key = os.environ.get("MISTRAL_API_KEY")
    if not api_key:
        print("Erreur : MISTRAL_API_KEY non définie (shell ou .env).", file=sys.stderr)
        sys.exit(1)

    input_file = Path(input_path)
    output_file = Path(output_path)

    if not input_file.exists():
        print(f"Erreur : fichier introuvable : {input_file}", file=sys.stderr)
        sys.exit(1)

    output_file.parent.mkdir(parents=True, exist_ok=True)

    try:
        from mistralai.client import Mistral
    except ImportError:
        print("mistralai non installé. Lancer : uv add mistralai", file=sys.stderr)
        sys.exit(1)

    client = Mistral(api_key=api_key)

    size_kb = input_file.stat().st_size / 1024
    print(f"Upload : {input_file.name} ({size_kb:.0f} Ko)…")
    with open(input_file, "rb") as f:
        uploaded = client.files.upload(
            file={"file_name": input_file.name, "content": f},
            purpose="ocr",
        )

    print(f"OCR en cours… (file_id={uploaded.id})")
    try:
        signed = client.files.get_signed_url(file_id=uploaded.id)
        response = client.ocr.process(
            model="mistral-ocr-latest",
            document={"type": "document_url", "document_url": signed.url},
            include_image_base64=False,
            extract_header=True,
            extract_footer=True,
        )
    finally:
        client.files.delete(file_id=uploaded.id)
        print("Fichier supprimé des serveurs Mistral.")

    pages = response.pages
    parts = [f"<!-- page {p.index + 1} -->\n\n{p.markdown}" for p in pages]
    markdown = "\n\n".join(parts)

    # Post-traitement
    markdown = fix_mistral_artifacts(markdown)
    markdown = fix_toc_spacing(markdown)
    markdown = fix_heading_levels(markdown)
    markdown = re.sub(r"[ \t]+$", "", markdown, flags=re.MULTILINE)
    markdown = markdown.rstrip("\n") + "\n"

    output_file.write_text(markdown, encoding="utf-8")
    print(f"✓ {input_file.name} → {output_file}  ({len(pages)} pages)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage : {sys.argv[0]} input.pdf output.md", file=sys.stderr)
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])
