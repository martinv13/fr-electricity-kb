"""Render a Diagram dataclass into an SVG string.

Uses only stdlib (xml.etree.ElementTree). No external graphics library required.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET

from .parser import Diagram, Message, Phase, Actor
from .theme import LAYOUT, THEME

# Namespace used for all SVG elements when parsing back the output.
_SVG_NS = "http://www.w3.org/2000/svg"


def render(diagram: Diagram) -> str:
    """Return a self-contained SVG string for *diagram*."""
    return _Renderer(diagram).build()


class _Renderer:
    def __init__(self, diagram: Diagram) -> None:
        self.diagram = diagram
        self.actors = diagram.actors
        self._idx: dict[str, int] = {a.id: i for i, a in enumerate(self.actors)}
        palette = THEME["actor_colors"]
        self._color: dict[str, str] = {
            a.id: (a.color or palette[i % len(palette)])
            for i, a in enumerate(self.actors)
        }

    # ---- geometry helpers -----------------------------------------------

    def _cx(self, actor_id: str) -> float:
        """Center x of an actor's column."""
        return LAYOUT["margin_x"] + (self._idx[actor_id] + 0.5) * LAYOUT["col_width"]

    def _msg_h(self, msg: Message) -> int:
        return LAYOUT["msg_h"] + len(msg.data) * LAYOUT["msg_data_h"]

    def _phase_h(self, phase: Phase) -> int:
        return LAYOUT["phase_h"] + sum(self._msg_h(m) for m in phase.messages)

    @property
    def _width(self) -> int:
        return LAYOUT["margin_x"] * 2 + len(self.actors) * LAYOUT["col_width"]

    @property
    def _height(self) -> int:
        h = LAYOUT["margin_y"] + LAYOUT["actor_h"] + LAYOUT["actor_gap"]
        h += sum(self._phase_h(p) for p in self.diagram.phases)
        return h + LAYOUT["margin_y"]

    # ---- marker helpers -------------------------------------------------

    @staticmethod
    def _mid(color: str) -> str:
        """Stable SVG marker id derived from a hex color string."""
        return "ah" + color.lstrip("#")

    def _add_markers(self, defs: ET.Element) -> None:
        seen: set[str] = set()
        for actor in self.actors:
            c = self._color[actor.id]
            if c not in seen:
                seen.add(c)
                self._make_arrowhead(defs, self._mid(c), c)
        fin = THEME["financial"]
        if fin not in seen:
            self._make_arrowhead(defs, self._mid(fin), fin)

    @staticmethod
    def _make_arrowhead(defs: ET.Element, mid: str, color: str) -> None:
        m = ET.SubElement(defs, "marker", {
            "id": mid,
            "viewBox": "0 0 10 10",
            "refX": "9", "refY": "5",
            "markerWidth": "6", "markerHeight": "6",
            "orient": "auto",
        })
        ET.SubElement(m, "path", {"d": "M0,1 L10,5 L0,9 Z", "fill": color})

    # ---- main build -----------------------------------------------------

    def build(self) -> str:
        L = LAYOUT
        T = THEME
        W, H = self._width, self._height

        svg = ET.Element("svg", {
            "viewBox": f"0 0 {W} {H}",
            "xmlns": _SVG_NS,
            "width": str(W),
            "height": str(H),
        })

        # White background
        ET.SubElement(svg, "rect", {"width": str(W), "height": str(H), "fill": T["bg"]})

        # Arrowhead marker definitions
        defs = ET.SubElement(svg, "defs")
        self._add_markers(defs)

        y_box_top = L["margin_y"]
        y_lifeline_top = y_box_top + L["actor_h"]
        y_content = y_lifeline_top + L["actor_gap"]

        # Phase bands + messages (drawn first, lifelines & actor boxes on top)
        y = y_content
        for phase in self.diagram.phases:
            ph = self._phase_h(phase)
            self._draw_phase_band(svg, phase, y, ph, W)
            y += L["phase_h"]
            for msg in phase.messages:
                mh = self._msg_h(msg)
                self._draw_message(svg, msg, y, mh)
                y += mh

        # Lifelines
        y_lifeline_bot = H - L["margin_y"]
        for actor in self.actors:
            cx = self._cx(actor.id)
            ET.SubElement(svg, "line", {
                "x1": f"{cx:.1f}", "y1": f"{y_lifeline_top:.1f}",
                "x2": f"{cx:.1f}", "y2": f"{y_lifeline_bot:.1f}",
                "stroke": self._color[actor.id],
                "stroke-width": "1",
                "stroke-dasharray": "4 4",
                "opacity": "0.4",
            })

        # Actor header boxes (on top of lifelines)
        for actor in self.actors:
            self._draw_actor_box(svg, actor, y_box_top)

        ET.indent(svg, space="  ")
        return ET.tostring(svg, encoding="unicode", xml_declaration=False)

    # ---- drawing helpers ------------------------------------------------

    def _draw_actor_box(self, svg: ET.Element, actor: Actor, y: float) -> None:
        L = LAYOUT
        color = self._color[actor.id]
        cx = self._cx(actor.id)
        bw, bh = 120, L["actor_h"]
        ET.SubElement(svg, "rect", {
            "x": f"{cx - bw / 2:.1f}", "y": f"{y:.1f}",
            "width": str(bw), "height": str(bh),
            "fill": THEME["surface"],
            "stroke": color, "stroke-width": "2", "rx": "6",
        })
        t = ET.SubElement(svg, "text", {
            "x": f"{cx:.1f}", "y": f"{y + bh / 2 + 5:.1f}",
            "text-anchor": "middle",
            "font-family": "sans-serif",
            "font-size": "13", "font-weight": "600",
            "fill": color,
        })
        t.text = actor.label

    def _draw_phase_band(
        self, svg: ET.Element, phase: Phase, y: float, ph: int, W: int
    ) -> None:
        L = LAYOUT
        T = THEME
        bg = self._color.get(
            phase.messages[0].from_actor if phase.messages else self.actors[0].id,
            T["muted"],
        )
        ET.SubElement(svg, "rect", {
            "x": f"{L['margin_x']:.1f}", "y": f"{y:.1f}",
            "width": f"{W - 2 * L['margin_x']:.1f}", "height": f"{ph:.1f}",
            "fill": bg, "fill-opacity": str(T["phase_bg_opacity"]), "rx": "4",
        })
        ty = y + L["phase_h"] / 2 + 4
        label = phase.label.upper()
        if phase.note:
            label += f"  —  {phase.note}"
        lbl = ET.SubElement(svg, "text", {
            "x": f"{L['margin_x'] + 10:.1f}", "y": f"{ty:.1f}",
            "font-family": "sans-serif",
            "font-size": "10", "font-weight": "700",
            "fill": T["muted"],
        })
        lbl.text = label
        if phase.loop:
            loop_t = ET.SubElement(svg, "text", {
                "x": f"{W - L['margin_x'] - 8:.1f}", "y": f"{ty:.1f}",
                "font-family": "sans-serif",
                "font-size": "14", "fill": T["muted"],
                "text-anchor": "end",
            })
            loop_t.text = "↻"

    def _draw_message(self, svg: ET.Element, msg: Message, y: float, mh: float) -> None:
        T = THEME
        color = T["financial"] if msg.style == "financial" else self._color[msg.from_actor]
        x1 = self._cx(msg.from_actor)
        x2 = self._cx(msg.to_actor)
        is_self = msg.style == "self" or msg.from_actor == msg.to_actor

        arrow_y = y + 22  # arrow line sits 22 px from the top of the message slot
        lx = x1 + 36 if is_self else (x1 + x2) / 2

        # Message label (above arrow)
        t = ET.SubElement(svg, "text", {
            "x": f"{lx:.1f}", "y": f"{arrow_y - 7:.1f}",
            "text-anchor": "middle",
            "font-family": "sans-serif",
            "font-size": "12", "fill": T["text"],
        })
        t.text = msg.label

        # Data items (below arrow, monospace, muted) — one <text> per item
        for i, item in enumerate(msg.data):
            ET.SubElement(svg, "text", {
                "x": f"{lx:.1f}",
                "y": f"{arrow_y + 15 + i * LAYOUT['msg_data_h']:.1f}",
                "text-anchor": "middle",
                "font-family": "monospace",
                "font-size": "9",
                "fill": T["muted"],
            }).text = item

        # Arrow
        mid = self._mid(color)
        if is_self:
            # Rectangular loop to the right of the lifeline
            r = 30
            d = (
                f"M {x1:.1f},{arrow_y:.1f} "
                f"L {x1 + r:.1f},{arrow_y:.1f} "
                f"L {x1 + r:.1f},{arrow_y + 14:.1f} "
                f"L {x1:.1f},{arrow_y + 14:.1f}"
            )
            ET.SubElement(svg, "path", {
                "d": d, "fill": "none",
                "stroke": color, "stroke-width": "1.5",
                "marker-end": f"url(#{mid})",
            })
        else:
            attrs: dict[str, str] = {
                "x1": f"{x1:.1f}", "y1": f"{arrow_y:.1f}",
                "x2": f"{x2:.1f}", "y2": f"{arrow_y:.1f}",
                "stroke": color, "stroke-width": "1.5",
                "marker-end": f"url(#{mid})",
            }
            if msg.style == "return":
                attrs["stroke-dasharray"] = "5 3"
            ET.SubElement(svg, "line", attrs)
