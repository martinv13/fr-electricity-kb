"""Tests for plugins.sequence.fence."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

from sequence_plugin.fence import fence_sequence

FIXTURES = Path(__file__).parent / "fixtures"
FOURNISSEUR_YAML = (FIXTURES / "fournisseur.yaml").read_text()

MINIMAL_YAML = """
actors:
  - id: A
    label: Actor A
  - id: B
    label: Actor B
phases:
  - id: P1
    label: Phase 1
    messages:
      - from: A
        to: B
        label: Hello
"""

# Sentinel values for unused pymdownx arguments
_LANG = "sequence"
_CSS = "sequence-diagram"
_OPTS: dict = {}
_MD = None


# ---- happy path -------------------------------------------------------------


def test_returns_string():
    result = fence_sequence(MINIMAL_YAML, _LANG, _CSS, _OPTS, _MD)
    assert isinstance(result, str)


def test_wraps_in_sequence_diagram_div():
    result = fence_sequence(MINIMAL_YAML, _LANG, _CSS, _OPTS, _MD)
    assert result.startswith('<div class="sequence-diagram">')
    assert result.endswith("</div>")


def test_contains_svg_element():
    result = fence_sequence(MINIMAL_YAML, _LANG, _CSS, _OPTS, _MD)
    assert "<svg" in result


def test_svg_is_valid_xml():
    result = fence_sequence(MINIMAL_YAML, _LANG, _CSS, _OPTS, _MD)
    # Strip the outer div and parse the SVG
    svg_str = result.removeprefix('<div class="sequence-diagram">').removesuffix("</div>")
    ET.fromstring(svg_str)  # should not raise


def test_fournisseur_fixture_renders():
    result = fence_sequence(FOURNISSEUR_YAML, _LANG, _CSS, _OPTS, _MD)
    assert '<div class="sequence-diagram">' in result
    assert "sequence-diagram--error" not in result


def test_actor_label_in_output():
    result = fence_sequence(FOURNISSEUR_YAML, _LANG, _CSS, _OPTS, _MD)
    assert "Fournisseur" in result
    assert "Client" in result


def test_unused_args_are_ignored():
    # pymdownx passes language, css_class, options, md — they should not affect output
    r1 = fence_sequence(MINIMAL_YAML, "sequence", "sequence-diagram", {}, None)
    r2 = fence_sequence(MINIMAL_YAML, "other", "other-class", {"key": "val"}, object())
    # SVG content should be identical regardless of these args
    svg1 = r1.removeprefix('<div class="sequence-diagram">').removesuffix("</div>")
    svg2 = r2.removeprefix('<div class="sequence-diagram">').removesuffix("</div>")
    assert svg1 == svg2


# ---- error handling ---------------------------------------------------------


def test_invalid_yaml_returns_error_div():
    result = fence_sequence("{ bad yaml: [", _LANG, _CSS, _OPTS, _MD)
    assert "sequence-diagram--error" in result
    assert "<pre>" in result
    assert "Erreur de parsing" in result


def test_schema_error_returns_error_div():
    result = fence_sequence("actors: []\nphases: []", _LANG, _CSS, _OPTS, _MD)
    assert "sequence-diagram--error" in result
    assert "<pre>" in result


def test_error_never_raises():
    for bad_source in [
        "",
        "null",
        "- just\n- a\n- list",
        "{ bad yaml: [",
        "actors: [{id: A}]\nphases: [{id: P1, label: L, messages: [{from: MISSING, to: A, label: x}]}]",
    ]:
        result = fence_sequence(bad_source, _LANG, _CSS, _OPTS, _MD)
        assert isinstance(result, str)
        assert "sequence-diagram" in result


def test_error_message_is_html_escaped():
    # Inject characters that would break HTML if unescaped
    # Actor label with < > — won't reach the error path, but the ParseError
    # message itself may contain special chars from the YAML source.
    # Force a ParseError whose message contains < and >:
    bad = "actors:\n  - id: A\n    label: A\nphases:\n  - id: P\n    label: P\n    messages:\n      - from: A\n        to: <script>\n        label: x\n"
    result = fence_sequence(bad, _LANG, _CSS, _OPTS, _MD)
    # If the actor id "<script>" appears in the error, it must be escaped
    assert "<script>" not in result or "sequence-diagram--error" in result
    # Either it rendered fine or the error is safely escaped
    if "sequence-diagram--error" in result:
        assert "&lt;" in result or "<script>" not in result


def test_no_error_div_on_success():
    result = fence_sequence(MINIMAL_YAML, _LANG, _CSS, _OPTS, _MD)
    assert "sequence-diagram--error" not in result
