"""pymdownx.superfences custom formatter for ``sequence`` code blocks."""

from __future__ import annotations

import html

from .parser import ParseError, parse
from .renderer import render


def fence_sequence(
    source: str,
    language: str,
    css_class: str,
    options: dict,
    md,
    **kwargs,
) -> str:
    """Render a YAML sequence block as an inline SVG div.

    On parse or render failure, returns a visible error block instead of
    crashing the MkDocs build.
    """
    try:
        svg = render(parse(source))
        return f'<div class="sequence-diagram">{svg}</div>'
    except ParseError as exc:
        safe_msg = html.escape(str(exc))
        return (
            '<div class="sequence-diagram sequence-diagram--error">'
            f"<pre>Erreur de parsing : {safe_msg}</pre>"
            "</div>"
        )
    except Exception as exc:  # noqa: BLE001
        safe_msg = html.escape(str(exc))
        return (
            '<div class="sequence-diagram sequence-diagram--error">'
            f"<pre>Erreur inattendue : {safe_msg}</pre>"
            "</div>"
        )
