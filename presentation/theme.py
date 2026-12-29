"""
theme.py — Locked design tokens, typography scale, margins, and 12-column grid helpers.
Palette: Deep Pine & Warm Ochre (primary/secondary) + Oxblood Crimson & Slate Steel
(negative contrast & multi-series diversity), anchored on warm alabaster neutrals.
"""

from __future__ import annotations

from dataclasses import dataclass
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


def hex_to_rgb(hex_str: str) -> RGBColor:
    """Convert '#RRGGBB' hex string to python-pptx RGBColor."""
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


# ---------------------------------------------------------------------------
# 1. Locked Color System (DESIGN.md Section 1)
# ---------------------------------------------------------------------------
HEX = {
    # Surfaces & Canvas
    "ivory_canvas": "#FAF9F5",
    "ivory_card": "#F5F4ED",
    "stone_mat": "#E8E6DC",
    "paper_white": "#FFFFFF",
    "slate_dark": "#141413",
    # Inks
    "ink_primary": "#141413",
    "ink_secondary": "#30302E",
    "ink_muted": "#5E5D59",
    "ink_dim": "#87867F",
    # Borders & Chart Outlines
    "border_strong": "#C2C0B6",
    "border_hairline": "#DEDCD1",
    "border_subtle": "#F0EEE6",
    "chart_stroke": "#3D3D3A",
    "cloud_light": "#D1CFC5",
    "oat_neutral": "#B0AEA5",
    # Locked Semantic Accents (Solid)
    "pine_primary": "#2B6E5C",    # Primary / positive highlight / proposed method
    "pine_deep": "#1E5244",       # Deep pine emphasis, kickers, active arrows
    "ochre_accent": "#C7823B",    # Secondary / minor details / reference lines
    "crimson_accent": "#9E3B3B",  # Negative / gaps / bottlenecks / issues
    "crimson_deep": "#7D2A2A",    # Deep crimson emphasis
    "slate_steel": "#466D8A",     # Supporting cool series / multi-class diversity
    # Exact 12% & 15% Alpha-Composited Tint Fills (over #FAF9F5)
    "pine_tint_12": "#E1E8E3",
    "pine_tint_15": "#DBE4DE",
    "pine_deep_tint_12": "#E0E5E0",
    "ochre_tint_12": "#F4EBDF",
    "ochre_tint_15": "#F2E7D9",
    "crimson_tint_12": "#EFE2DF",
    "crimson_tint_15": "#ECDCD9",
    "crimson_deep_tint_12": "#EBE0DD",
    "slate_tint_12": "#E4E8E8",
    "slate_tint_15": "#DFE4E5",
    "oat_tint_12": "#F1F0EB",
}

COLORS = {name: hex_to_rgb(val) for name, val in HEX.items()}

# Ordered categorical chart palette (DESIGN.md Section 5.1)
CHART_PALETTE = [
    HEX["pine_primary"],    # #2B6E5C — primary / proposed / positive
    HEX["slate_steel"],     # #466D8A — secondary cool series
    HEX["ochre_accent"],    # #C7823B — tertiary / minor detail / reference
    HEX["crimson_accent"],  # #9E3B3B — contrast / negative / bottleneck / ablation
    HEX["oat_neutral"],     # #B0AEA5 — neutral baseline / control
]


# ---------------------------------------------------------------------------
# 2. Typography Pairing & 16:9 Projector Scale (Hard floors: >=18pt body, >=14pt labels)
# ---------------------------------------------------------------------------
FONTS = {
    "serif": "Georgia",       # Universal fallback for Lora
    "sans": "Arial",          # Universal fallback for Inter
    "mono": "Consolas",       # Universal fallback for JetBrains Mono
}

FONT_STACKS = {
    "serif": "'Lora', 'Georgia', serif",
    "sans": "'Inter', 'Arial', sans-serif",
    "mono": "'JetBrains Mono', 'Consolas', monospace",
}

TYPE_SCALE = {
    "cover_display": Pt(40),
    "cover_subtitle": Pt(20),
    "slide_title": Pt(28),
    "section_heading": Pt(22),
    "lead_callout": Pt(20),
    "body": Pt(18),           # Hard floor: >= 18pt
    "table_body": Pt(15),     # Compact tabular data (>= 14pt)
    "table_header": Pt(14),   # Hard floor: >= 14pt
    "kicker": Pt(14),         # Hard floor: >= 14pt (uppercase mono)
    "diagram_title": Pt(16),
    "diagram_label": Pt(14),  # Hard floor: >= 14pt
    "code_pill": Pt(14),
    "caption": Pt(14),        # Hard floor: >= 14pt
    "footnote": Pt(12),       # Permitted 12pt only for bottom-edge source note
    "slide_number": Pt(14),   # Mono counter
}


# ---------------------------------------------------------------------------
# 3. Canvas, Margins & 12-Column Grid Geometry (in inches)
# ---------------------------------------------------------------------------
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.500)

SLIDE_W_IN = 13.333
SLIDE_H_IN = 7.500

MARGIN_LEFT_IN = 0.667
MARGIN_RIGHT_IN = 0.666
CONTENT_W_IN = 12.000
MARGIN_TOP_IN = 0.450
MARGIN_BOTTOM_IN = 0.320

GRID_COLS = 12
COL_W_IN = 0.835
GUTTER_IN = 0.180
COL_PITCH_IN = COL_W_IN + GUTTER_IN  # 1.015"

# Vertical Zones (DESIGN.md Section 3.3)
HEADER_TOP_IN = 0.450
KICKER_H_IN = 0.240
TITLE_TOP_IN = 0.710
TITLE_H_IN = 0.620
HEADER_RULE_Y_IN = 1.420

CONTENT_TOP_IN = 1.600
CONTENT_BOTTOM_IN = 6.650
CONTENT_H_IN = CONTENT_BOTTOM_IN - CONTENT_TOP_IN  # 5.050"

FOOTNOTE_TOP_IN = 6.850
FOOTNOTE_H_IN = 0.330

STROKE_SUBTLE = Pt(0.75)
STROKE_HAIRLINE = Pt(1.0)
STROKE_ACCENT = Pt(1.25)


@dataclass(frozen=True)
class Box:
    """Rectangle coordinates in inches."""
    left: float
    top: float
    width: float
    height: float

    @property
    def right(self) -> float:
        return self.left + self.width

    @property
    def bottom(self) -> float:
        return self.top + self.height

    def as_inches(self):
        return Inches(self.left), Inches(self.top), Inches(self.width), Inches(self.height)


def col_x(col_start: int) -> float:
    """Return x_start (inches) for 1-indexed column `col_start` (1..12)."""
    if not (1 <= col_start <= GRID_COLS):
        raise ValueError(f"col_start must be in 1..{GRID_COLS}, got {col_start}")
    return MARGIN_LEFT_IN + (col_start - 1) * COL_PITCH_IN


def col_span_w(col_start: int, col_end: int) -> float:
    """Return total width (inches) spanning 1-indexed columns [col_start..col_end]."""
    if not (1 <= col_start <= col_end <= GRID_COLS):
        raise ValueError(f"Invalid column span {col_start}..{col_end}")
    n = col_end - col_start + 1
    return n * COL_W_IN + (n - 1) * GUTTER_IN


def grid_box(col_start: int, col_end: int, top: float, height: float) -> Box:
    """Return a Box aligned to the 12-column grid."""
    return Box(
        left=col_x(col_start),
        top=top,
        width=col_span_w(col_start, col_end),
        height=height,
    )
