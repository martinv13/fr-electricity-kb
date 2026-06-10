#!/usr/bin/env python3
"""
Convertit un PDF en markdown.

- Mistral OCR si MISTRAL_API_KEY définie dans l'environnement ou dans .env (recommandé)
- Extraction PyMuPDF sinon (fallback, pas de reconstitution de tableaux)

Usage :
  uv run python scripts/pdf_to_md.py input.pdf output.md

Pour les Règles de Marché RTE (post-traitement fix_rm_md intégré), utiliser
pdf_to_md_mistral.py directement.
"""

import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from fix_rm_md import fix_mistral_artifacts


def _load_dotenv() -> None:
    env_path = Path(__file__).parent.parent / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def _convert_mistral(input_file: Path, output_file: Path, api_key: str) -> None:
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
    markdown = fix_mistral_artifacts(markdown)
    markdown = re.sub(r"[ \t]+$", "", markdown, flags=re.MULTILINE)
    markdown = markdown.rstrip("\n") + "\n"

    output_file.write_text(markdown, encoding="utf-8")
    print(f"✓ {input_file.name} → {output_file}  ({len(pages)} pages, Mistral OCR)")


def _convert_pymupdf(input_file: Path, output_file: Path) -> None:
    try:
        import fitz
    except ImportError:
        print("pymupdf non installé. Lancer : uv add pymupdf", file=sys.stderr)
        sys.exit(1)

    doc = fitz.open(str(input_file))
    parts = [f"<!-- page {i+1} -->\n\n{page.get_text().strip()}" for i, page in enumerate(doc)]
    markdown = "\n\n".join(parts).rstrip("\n") + "\n"
    output_file.write_text(markdown, encoding="utf-8")
    print(f"✓ {input_file.name} → {output_file}  ({len(doc)} pages, PyMuPDF)")
    print("  ⚠ Extraction brute — définir MISTRAL_API_KEY pour une meilleure qualité.")


def convert(input_path: str, output_path: str) -> None:
    _load_dotenv()
    input_file = Path(input_path)
    output_file = Path(output_path)

    if not input_file.exists():
        print(f"Erreur : fichier introuvable : {input_file}", file=sys.stderr)
        sys.exit(1)

    output_file.parent.mkdir(parents=True, exist_ok=True)

    api_key = os.environ.get("MISTRAL_API_KEY")
    if api_key:
        _convert_mistral(input_file, output_file, api_key)
    else:
        print("MISTRAL_API_KEY absente — conversion PyMuPDF (fallback).")
        _convert_pymupdf(input_file, output_file)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage : {sys.argv[0]} input.pdf output.md", file=sys.stderr)
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])
