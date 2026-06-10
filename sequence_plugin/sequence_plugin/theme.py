"""Colour palette and layout constants for the light-theme SVG renderer."""

from __future__ import annotations

THEME: dict = {
    "bg": "#ffffff",
    "surface": "#eef1f8",
    "border": "#c8cfe0",
    "text": "#1a1e2e",
    "muted": "#5a6280",
    # Amber dark enough to read on white, bright enough to stand out
    "financial": "#b06000",
    "phase_bg_opacity": 0.06,
    # Assigned in order to actors; override with Actor.color
    "actor_colors": [
        "#0277bd",  # blue
        "#2e7d32",  # green
        "#d84315",  # deep orange
        "#b71c1c",  # red
        "#6a1b9a",  # purple
        "#00695c",  # teal
        "#ad1457",  # pink
    ],
}

LAYOUT: dict = {
    "col_width": 160,    # px per actor column
    "margin_x": 24,      # left / right margin
    "margin_y": 40,      # top / bottom margin
    "actor_h": 36,       # actor header box height
    "actor_gap": 16,     # gap between header bottom and first phase top
    "phase_h": 32,       # phase label band height
    "msg_h": 48,         # height per message (no data)
    "msg_data_h": 13,    # height added per data item line
}
