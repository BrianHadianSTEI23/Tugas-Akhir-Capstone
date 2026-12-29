"""
theme.py — LOCKED v2.0 Design Tokens (3-Session Coherent Presentation System).
Single source of truth aligned with presentation/DESIGN.md.

Fonts locked:
  - sans  : Inter   (UI, headings, body, cover subtitle, kickers, diagrams, charts, progress bar)
  - serif : Georgia (Cover official titles, pull-statement quotes, math equations, caption tags)
  - mono  : Consolas (strictly reserved for raw code snippets only — NOT used globally)

Session palettes:
  - capstone : Warm Ochre dominant (subtle Deep Pine & Deep Cobalt only for track separation)
  - brian    : Deep Cobalt dominant (#1B4B80) on cool alabaster canvas (#F7F8FA)
  - karol    : Deep Pine dominant (#1E5244) on warm ivory canvas (#FAF9F5)
  - negative : Deep Oxblood Crimson (#9E3B3B / #7D2A2A) across all sessions
"""

from __future__ import annotations

from dataclasses import dataclass
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


def hex_to_rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def tint_hex(fg: str, bg: str, alpha: float = 0.12) -> str:
    r1, g1, b1 = int(fg[1:3], 16), int(fg[3:5], 16), int(fg[5:7], 16)
    r2, g2, b2 = int(bg[1:3], 16), int(bg[3:5], 16), int(bg[5:7], 16)
    return f"#{round(alpha*r1+(1-alpha)*r2):02X}{round(alpha*g1+(1-alpha)*g2):02X}{round(alpha*b1+(1-alpha)*b2):02X}"


# ---------------------------------------------------------------------------
# 1. Locked Session Palettes (v2.0)
# ---------------------------------------------------------------------------
SESSION_PALETTES = {
    "capstone": {
        "canvas": "#FAF9F5",
        "card": "#F5F4ED",
        "mat": "#E8E6DC",
        "white": "#FFFFFF",
        "ink": "#141413",
        "ink2": "#30302E",
        "muted": "#5E5D59",
        "dim": "#87867F",
        "border": "#DEDCD1",
        "border_strong": "#C2C0B6",
        "cloud": "#D1CFC5",
        "chart_stroke": "#3D3D3A",
        "primary": "#B87028",
        "primary_deep": "#8C531B",
        "primary_tint": tint_hex("#B87028", "#FAF9F5", 0.11),
        "sec_a": "#1E5244",      # Deep Pine (Karol track only)
        "sec_a_tint": tint_hex("#1E5244", "#FAF9F5", 0.12),
        "sec_b": "#1B4B80",      # Deep Cobalt (Brian track only)
        "sec_b_tint": tint_hex("#1B4B80", "#FAF9F5", 0.12),
        "crimson": "#9E3B3B",
        "crimson_deep": "#7D2A2A",
        "crimson_tint": tint_hex("#9E3B3B", "#FAF9F5", 0.11),
    },
    "brian": {
        "canvas": "#F7F8FA",
        "card": "#F0F2F5",
        "mat": "#E3E6EC",
        "white": "#FFFFFF",
        "ink": "#15181E",
        "ink2": "#2E333D",
        "muted": "#5A606B",
        "dim": "#858B96",
        "border": "#D6DAE2",
        "border_strong": "#B8BFC9",
        "cloud": "#CFD4DC",
        "chart_stroke": "#383E4A",
        "primary": "#1B4B80",
        "primary_deep": "#133760",
        "primary_tint": tint_hex("#1B4B80", "#F7F8FA", 0.11),
        "sec_a": "#C27D38",
        "sec_a_tint": tint_hex("#C27D38", "#F7F8FA", 0.11),
        "sec_b": "#2563A6",
        "sec_b_tint": tint_hex("#2563A6", "#F7F8FA", 0.11),
        "crimson": "#9E3B3B",
        "crimson_deep": "#7D2A2A",
        "crimson_tint": tint_hex("#9E3B3B", "#F7F8FA", 0.11),
    },
    "karol": {
        "canvas": "#FAF9F5",
        "card": "#F5F4ED",
        "mat": "#E8E6DC",
        "white": "#FFFFFF",
        "ink": "#141413",
        "ink2": "#30302E",
        "muted": "#5E5D59",
        "dim": "#87867F",
        "border": "#DEDCD1",
        "border_strong": "#C2C0B6",
        "cloud": "#D1CFC5",
        "chart_stroke": "#3D3D3A",
        "primary": "#1E5244",
        "primary_deep": "#143B31",
        "primary_tint": tint_hex("#1E5244", "#FAF9F5", 0.11),
        "sec_a": "#C7823B",
        "sec_a_tint": tint_hex("#C7823B", "#FAF9F5", 0.11),
        "sec_b": "#2B6E5C",
        "sec_b_tint": tint_hex("#2B6E5C", "#FAF9F5", 0.11),
        "crimson": "#9E3B3B",
        "crimson_deep": "#7D2A2A",
        "crimson_tint": tint_hex("#9E3B3B", "#FAF9F5", 0.11),
    },
}

# Default flat HEX mapping (backward-compatible with existing scripts -> Deep Pine / Karol palette)
HEX = {
    "ivory_canvas": "#FAF9F5",
    "ivory_card": "#F5F4ED",
    "stone_mat": "#E8E6DC",
    "paper_white": "#FFFFFF",
    "slate_dark": "#141413",
    "ink_primary": "#141413",
    "ink_secondary": "#30302E",
    "ink_muted": "#5E5D59",
    "ink_dim": "#87867F",
    "border_strong": "#C2C0B6",
    "border_hairline": "#DEDCD1",
    "border_subtle": "#F0EEE6",
    "chart_stroke": "#3D3D3A",
    "cloud_light": "#D1CFC5",
    "oat_neutral": "#B0AEA5",
    "pine_primary": "#1E5244",
    "pine_deep": "#143B31",
    "ochre_accent": "#B87028",
    "crimson_accent": "#9E3B3B",
    "crimson_deep": "#7D2A2A",
    "slate_steel": "#1B4B80",
    "pine_tint_12": "#E0E5E0",
    "pine_tint_15": "#D9E0DA",
    "pine_deep_tint_12": "#E0E5E0",
    "ochre_tint_12": "#F2E9DD",
    "ochre_tint_15": "#EFE5D6",
    "crimson_tint_12": "#EFE2DF",
    "crimson_tint_15": "#ECDCD9",
    "crimson_deep_tint_12": "#EBE0DD",
    "slate_tint_12": "#DDE3EC",
    "slate_tint_15": "#D7E0EB",
    "oat_tint_12": "#F1F0EB",
}

COLORS = {name: hex_to_rgb(val) for name, val in HEX.items()}

CHART_PALETTE = [
    HEX["pine_primary"],    # #1E5244
    HEX["slate_steel"],     # #1B4B80
    HEX["ochre_accent"],    # #B87028
    HEX["crimson_accent"],  # #9E3B3B
    HEX["oat_neutral"],     # #B0AEA5
]


# ---------------------------------------------------------------------------
# 2. Locked Typography & Per-Session Progress Segments
# ---------------------------------------------------------------------------
FONTS = {
    "serif": "Georgia",
    "sans": "Inter",
    "mono": "Consolas",     # Raw code snippets ONLY
}

FONT_STACKS = {
    "serif": "'Lora', 'Georgia', serif",
    "sans": "'Inter', 'Arial', sans-serif",
    "mono": "'JetBrains Mono', 'Consolas', monospace",
}

SESSION_PROGRESS_SEGMENTS = [
    "01 Pendahuluan",
    "02 Kajian Pustaka",
    "03 Metodologi",
    "04 Eksperimen",
    "05 Penutup",
]

LOCKED_DATE = "Januari 2027"
LOCKED_INSTITUTION = "Teknik Informatika\nSTEI ITB\nJanuari 2027"

TYPE_SCALE = {
    "cover_display": Pt(19.5),
    "cover_subtitle": Pt(14.5),
    "slide_title": Pt(24.5),
    "section_heading": Pt(22),
    "lead_callout": Pt(16),
    "body": Pt(15),
    "table_body": Pt(14.5),
    "table_header": Pt(13.8),
    "kicker": Pt(12.5),       # Inter regular (NOT italic), dash separator
    "diagram_title": Pt(16),
    "diagram_label": Pt(14),
    "caption": Pt(13.5),
    "slide_number": Pt(12),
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
MARGIN_TOP_IN = 0.440
MARGIN_BOTTOM_IN = 0.320

GRID_COLS = 12
COL_W_IN = 0.835
GUTTER_IN = 0.180
COL_PITCH_IN = COL_W_IN + GUTTER_IN  # 1.015"

HEADER_TOP_IN = 0.440
KICKER_H_IN = 0.280
TITLE_TOP_IN = 0.740
TITLE_H_IN = 0.520
HEADER_RULE_Y_IN = 1.350

CONTENT_TOP_IN = 1.560
CONTENT_BOTTOM_IN = 6.440
CONTENT_H_IN = CONTENT_BOTTOM_IN - CONTENT_TOP_IN

FOOTNOTE_TOP_IN = 6.860
FOOTNOTE_H_IN = 0.340

STROKE_SUBTLE = Pt(0.75)
STROKE_HAIRLINE = Pt(1.0)
STROKE_ACCENT = Pt(1.35)


@dataclass(frozen=True)
class Box:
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
    if not (1 <= col_start <= GRID_COLS):
        raise ValueError(f"col_start must be in 1..{GRID_COLS}, got {col_start}")
    return MARGIN_LEFT_IN + (col_start - 1) * COL_PITCH_IN


def col_span_w(col_start: int, col_end: int) -> float:
    if not (1 <= col_start <= col_end <= GRID_COLS):
        raise ValueError(f"Invalid column span {col_start}..{col_end}")
    n = col_end - col_start + 1
    return n * COL_W_IN + (n - 1) * GUTTER_IN


def grid_box(col_start: int, col_end: int, top: float, height: float) -> Box:
    return Box(
        left=col_x(col_start),
        top=top,
        width=col_span_w(col_start, col_end),
        height=height,
    )
