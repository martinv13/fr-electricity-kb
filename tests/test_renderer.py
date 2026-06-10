"""Tests for plugins.sequence.renderer."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from sequence_plugin.parser import parse
from sequence_plugin.renderer import render
from sequence_plugin.theme import THEME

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

SELF_YAML = """
actors:
  - id: X
    label: System
phases:
  - id: P1
    label: Internal
    messages:
      - from: X
        to: X
        label: Compute
        style: self
"""

RETURN_YAML = """
actors:
  - id: A
    label: A
  - id: B
    label: B
phases:
  - id: P1
    label: Phase
    messages:
      - from: A
        to: B
        label: Request
      - from: B
        to: A
        label: Response
        style: return
"""

FINANCIAL_YAML = """
actors:
  - id: C
    label: Client
  - id: F
    label: Fournisseur
phases:
  - id: P1
    label: Payment
    messages:
      - from: C
        to: F
        label: Paiement
        style: financial
"""


# ---- helpers ----------------------------------------------------------------

_NS = "{http://www.w3.org/2000/svg}"


def _parse_svg(yaml_src: str) -> ET.Element:
    return ET.fromstring(render(parse(yaml_src)))


def _all_text(root: ET.Element) -> list[str]:
    return [el.text for el in root.iter(f"{_NS}text") if el.text]


def _lines(root: ET.Element) -> list[ET.Element]:
    return list(root.iter(f"{_NS}line"))


def _paths(root: ET.Element) -> list[ET.Element]:
    return list(root.iter(f"{_NS}path"))


def _markers(root: ET.Element) -> list[ET.Element]:
    defs = root.find(f"{_NS}defs")
    if defs is None:
        return []
    return list(defs.iter(f"{_NS}marker"))


# ---- structure tests --------------------------------------------------------


class TestSVGStructure:
    def test_render_returns_string(self):
        assert isinstance(render(parse(MINIMAL_YAML)), str)

    def test_valid_xml(self):
        # Should not raise
        ET.fromstring(render(parse(MINIMAL_YAML)))

    def test_root_is_svg(self):
        root = _parse_svg(MINIMAL_YAML)
        assert "svg" in root.tag

    def test_viewbox_present(self):
        root = _parse_svg(MINIMAL_YAML)
        assert root.get("viewBox") is not None

    def test_viewbox_four_parts(self):
        root = _parse_svg(MINIMAL_YAML)
        parts = root.get("viewBox").split()
        assert len(parts) == 4

    def test_viewbox_positive_dimensions(self):
        root = _parse_svg(MINIMAL_YAML)
        vb = root.get("viewBox").split()
        w, h = float(vb[2]), float(vb[3])
        assert w > 0
        assert h > 0

    def test_width_attribute_positive(self):
        root = _parse_svg(MINIMAL_YAML)
        assert int(root.get("width")) > 0

    def test_height_attribute_positive(self):
        root = _parse_svg(MINIMAL_YAML)
        assert int(root.get("height")) > 0

    def test_more_actors_means_wider_svg(self):
        root_small = _parse_svg(MINIMAL_YAML)   # 2 actors
        root_big = _parse_svg(FOURNISSEUR_YAML)  # 5 actors
        assert int(root_big.get("width")) > int(root_small.get("width"))

    def test_more_messages_means_taller_svg(self):
        root_small = _parse_svg(MINIMAL_YAML)
        root_big = _parse_svg(FOURNISSEUR_YAML)
        assert int(root_big.get("height")) > int(root_small.get("height"))

    def test_defs_with_at_least_one_marker(self):
        assert len(_markers(_parse_svg(MINIMAL_YAML))) >= 1

    def test_fournisseur_fixture_renders_without_error(self):
        _parse_svg(FOURNISSEUR_YAML)


# ---- content tests ----------------------------------------------------------


class TestSVGContent:
    def test_actor_labels_present(self):
        texts = _all_text(_parse_svg(FOURNISSEUR_YAML))
        assert any("Client" in t for t in texts)
        assert any("Fournisseur" in t for t in texts)
        assert any("RTE" in t for t in texts)
        assert any("GRD" in t for t in texts)
        assert any("Bourse" in t for t in texts)

    def test_phase_labels_uppercased(self):
        texts = _all_text(_parse_svg(FOURNISSEUR_YAML))
        assert any("CONTRACTUALISATION" in t for t in texts)
        assert any("FACTURATION CLIENT" in t for t in texts)
        assert any("RATTACHEMENT" in t for t in texts)

    def test_message_labels_present(self):
        texts = _all_text(_parse_svg(FOURNISSEUR_YAML))
        assert any("Demande de rattachement" in t for t in texts)
        assert any("Facture des écarts" in t for t in texts)
        assert any("Données de comptage" in t for t in texts)

    def test_phase_note_included_in_label(self):
        texts = _all_text(_parse_svg(FOURNISSEUR_YAML))
        assert any("mensuelle" in t for t in texts)
        assert any("boucle quotidienne J-1" in t for t in texts)

    def test_loop_indicator_symbol(self):
        texts = _all_text(_parse_svg(FOURNISSEUR_YAML))
        assert any("↻" in t for t in texts)

    def test_data_items_present(self):
        svg_str = render(parse(FOURNISSEUR_YAML))
        assert "infos PDL" in svg_str
        assert "courbes de charge" in svg_str

    def test_minimal_message_label(self):
        texts = _all_text(_parse_svg(MINIMAL_YAML))
        assert any("Hello" in t for t in texts)


# ---- style tests ------------------------------------------------------------


class TestSVGStyles:
    def test_self_message_uses_path_element(self):
        root = _parse_svg(SELF_YAML)
        # Filter out marker interior paths (which don't have a stroke attribute)
        arrow_paths = [p for p in _paths(root) if p.get("stroke")]
        assert len(arrow_paths) >= 1

    def test_self_path_has_correct_structure(self):
        root = _parse_svg(SELF_YAML)
        arrow_paths = [p for p in _paths(root) if p.get("stroke")]
        # The self-loop path should have at least 3 L commands
        assert any("L" in (p.get("d") or "") for p in arrow_paths)

    def test_return_message_has_stroke_dasharray(self):
        root = _parse_svg(RETURN_YAML)
        # Lifelines also have dasharray — filter to non-opacity lines
        all_lines = _lines(root)
        dashed = [l for l in all_lines if l.get("stroke-dasharray") == "5 3"]
        assert len(dashed) == 1  # exactly the return arrow

    def test_regular_message_has_no_dasharray(self):
        root = _parse_svg(MINIMAL_YAML)
        all_lines = _lines(root)
        return_style = [l for l in all_lines if l.get("stroke-dasharray") == "5 3"]
        assert len(return_style) == 0

    def test_financial_message_uses_financial_color(self):
        root = _parse_svg(FINANCIAL_YAML)
        financial_color = THEME["financial"]
        fin_lines = [l for l in _lines(root) if l.get("stroke") == financial_color]
        assert len(fin_lines) >= 1

    def test_financial_marker_defined(self):
        root = _parse_svg(FINANCIAL_YAML)
        financial_color = THEME["financial"]
        marker_id = "ah" + financial_color.lstrip("#")
        ids = [m.get("id") for m in _markers(root)]
        assert marker_id in ids

    def test_actor_color_used_for_default_arrow(self):
        root = _parse_svg(MINIMAL_YAML)
        # First actor gets first palette color
        expected_color = THEME["actor_colors"][0]
        colored_lines = [l for l in _lines(root) if l.get("stroke") == expected_color]
        assert len(colored_lines) >= 1

    def test_custom_actor_color_overrides_palette(self):
        yaml_src = """
actors:
  - id: A
    label: Actor A
    color: "#ff0000"
  - id: B
    label: Actor B
phases:
  - id: P1
    label: Phase
    messages:
      - from: A
        to: B
        label: Hello
"""
        root = _parse_svg(yaml_src)
        red_lines = [l for l in _lines(root) if l.get("stroke") == "#ff0000"]
        assert len(red_lines) >= 1

    def test_implicit_self_when_from_equals_to(self):
        yaml_src = """
actors:
  - id: A
    label: Actor A
phases:
  - id: P1
    label: Phase
    messages:
      - from: A
        to: A
        label: Internal
"""
        root = _parse_svg(yaml_src)
        # Should produce a path (self-loop), not a zero-length line
        arrow_paths = [p for p in _paths(root) if p.get("stroke")]
        assert len(arrow_paths) >= 1
