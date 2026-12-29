"""
compare_palettes.py — Renders the Cover / Title Slide in all 4 candidate palettes
into output/palette_comparison.pptx (plus a 2x2 PNG contact sheet for side-by-side review).
"""

from __future__ import annotations

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

import theme as T


PALETTES = [
    {
        "id": "01",
        "name": "Deep Pine & Warm Ochre",
        "subtitle_tag": "WARM EDITORIAL  ·  EASIEST DROP-IN",
        "canvas": "#FAF9F5",
        "card": "#F5F4ED",
        "mat": "#E8E6DC",
        "ink_primary": "#141413",
        "ink_secondary": "#30302E",
        "ink_muted": "#5E5D59",
        "border": "#DEDCD1",
        "border_strong": "#C2C0B6",
        "accent": "#2B6E5C",
        "accent_deep": "#1E5244",
        "accent_tint": "#E1E8E3",
        "secondary": "#C7823B",
        "error": "#B84A42",
    },
    {
        "id": "02",
        "name": "Mineral Cobalt & Warm Amber",
        "subtitle_tag": "CRISP ROBOTICS & SYSTEMS",
        "canvas": "#F7F8FA",
        "card": "#F0F2F5",
        "mat": "#E3E6EC",
        "ink_primary": "#15181E",
        "ink_secondary": "#2E333D",
        "ink_muted": "#5A606B",
        "border": "#D6DAE2",
        "border_strong": "#B8BFC9",
        "accent": "#2563A6",
        "accent_deep": "#1B4B80",
        "accent_tint": "#DEE6F0",
        "secondary": "#C27D38",
        "error": "#B84242",
    },
    {
        "id": "03",
        "name": "Swiss Indigo & Mineral Teal",
        "subtitle_tag": "MODERN ML LAB  ·  HIGH CONTRAST",
        "canvas": "#F9F9FB",
        "card": "#F2F3F7",
        "mat": "#E6E8EF",
        "ink_primary": "#161822",
        "ink_secondary": "#2D3142",
        "ink_muted": "#5B5F70",
        "border": "#D8DBE5",
        "border_strong": "#BABFD0",
        "accent": "#4353B2",
        "accent_deep": "#323F8F",
        "accent_tint": "#E3E5F2",
        "secondary": "#2E807D",
        "error": "#C04851",
    },
    {
        "id": "04",
        "name": "Warm Parchment & Oxblood",
        "subtitle_tag": "HIGH-CONTRAST ACADEMIC",
        "canvas": "#FAF8F5",
        "card": "#F4F1EC",
        "mat": "#E7E3DB",
        "ink_primary": "#171514",
        "ink_secondary": "#332F2C",
        "ink_muted": "#615C56",
        "border": "#DDD7CE",
        "border_strong": "#C0B9AE",
        "accent": "#9E3B3B",
        "accent_deep": "#7D2A2A",
        "accent_tint": "#EFE1DF",
        "secondary": "#466D8A",
        "error": "#647D52",
    },
]


def rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def no_shadow(shape) -> None:
    shape.shadow.inherit = False
    spPr = shape._element.find(qn("p:spPr"))
    if spPr is None:
        return
    eff = spPr.find(qn("a:effectLst"))
    if eff is not None:
        spPr.remove(eff)
    spPr.append(OxmlElement("a:effectLst"))


def add_rect(slide, left: float, top: float, w: float, h: float, fill_hex: str | None, line_hex: str | None = None, line_pt: float = 0.9):
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(w), Inches(h))
    if fill_hex:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill_hex)
    else:
        s.fill.background()
    if line_hex:
        s.line.color.rgb = rgb(line_hex)
        s.line.width = Pt(line_pt)
    else:
        s.line.fill.background()
    no_shadow(s)
    return s


def add_oval(slide, left: float, top: float, w: float, h: float, fill_hex: str | None, line_hex: str | None = None, line_pt: float = 1.0):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left), Inches(top), Inches(w), Inches(h))
    if fill_hex:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill_hex)
    else:
        s.fill.background()
    if line_hex:
        s.line.color.rgb = rgb(line_hex)
        s.line.width = Pt(line_pt)
    else:
        s.line.fill.background()
    no_shadow(s)
    return s


def add_text(slide, left: float, top: float, w: float, h: float, text: str, *, font: str, size_pt: float, color_hex: str, bold: bool = False, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing: float = 1.15, spc: str | None = None):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size_pt)
    r.font.bold = bold
    r.font.color.rgb = rgb(color_hex)
    if spc:
        r._r.get_or_add_rPr().set("spc", spc)
    return tb


def build_palette_slide(prs: Presentation, pal: dict, idx: int, total: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = rgb(pal["canvas"])

    # --- Right-side minimalist geometric accent (mirrors Slide 1) ---
    cx_left = 9.05
    cy_top = 1.48
    size = 3.55

    add_rect(slide, cx_left, cy_top, size, size, pal["card"], pal["border"], 1.0)
    add_oval(slide, cx_left + 0.42, cy_top + 0.42, size - 0.84, size - 0.84, None, pal["border_strong"], 1.0)
    add_oval(slide, cx_left + 0.92, cy_top + 0.92, size - 1.84, size - 1.84, pal["accent_tint"], pal["accent"], 1.25)
    add_oval(slide, cx_left + size / 2 - 0.14, cy_top + size / 2 - 0.14, 0.28, 0.28, pal["accent"], None)

    # Fine crosshairs
    add_rect(slide, cx_left + 0.15, cy_top + size / 2, size - 0.30, 0.011, pal["border"], None)
    add_rect(slide, cx_left + size / 2, cy_top + 0.15, 0.011, size - 0.30, pal["border"], None)

    # Secondary accent orbital node
    add_oval(slide, cx_left + size - 0.56, cy_top + 0.98, 0.20, 0.20, pal["secondary"], None)

    # Label below geometric accent
    add_text(
        slide, cx_left, cy_top + size + 0.14, size, 0.28,
        f"OPTION {pal['id']} · {pal['name'].upper()}",
        font=T.FONTS["mono"], size_pt=10.5, color_hex=pal["ink_muted"],
        align=PP_ALIGN.RIGHT, line_spacing=1.0,
    )

    # Compact swatch strip below right graphic (for instant visual verification)
    swatches = [
        ("MAT", pal["mat"]),
        ("TINT", pal["accent_tint"]),
        ("PRI", pal["accent"]),
        ("SEC", pal["secondary"]),
    ]
    sw_w = 0.78
    sw_gap = 0.143
    sw_top = cy_top + size + 0.54
    for i, (label, hex_code) in enumerate(swatches):
        sx = cx_left + i * (sw_w + sw_gap)
        add_rect(slide, sx, sw_top, sw_w, 0.34, hex_code, pal["border_strong"], 0.6)
        add_text(
            slide, sx, sw_top + 0.38, sw_w, 0.22,
            hex_code,
            font=T.FONTS["mono"], size_pt=9.5, color_hex=pal["ink_muted"],
            align=PP_ALIGN.CENTER, line_spacing=1.0,
        )

    # --- Top-left monospace kicker (includes palette tag) ---
    add_text(
        slide, T.MARGIN_LEFT_IN, 0.92, 7.90, 0.28,
        f"PALETTE {pal['id']}  ·  {pal['subtitle_tag']}",
        font=T.FONTS["mono"], size_pt=14, color_hex=pal["accent_deep"],
        line_spacing=1.1, spc="60",
    )

    # --- Signature mixed Bold Sans + Regular Serif Title ---
    tb = slide.shapes.add_textbox(Inches(T.MARGIN_LEFT_IN), Inches(1.52), Inches(7.94), Inches(2.40))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)

    p = tf.paragraphs[0]
    p.line_spacing = 1.15
    r1 = p.add_run()
    r1.text = "Memory-Augmented VLA\n"
    r1.font.name = T.FONTS["sans"]
    r1.font.size = Pt(40)
    r1.font.bold = True
    r1.font.color.rgb = rgb(pal["ink_primary"])

    r2 = p.add_run()
    r2.text = "for long-horizon robotic manipulation under partial observability."
    r2.font.name = T.FONTS["serif"]
    r2.font.size = Pt(31)
    r2.font.color.rgb = rgb(pal["ink_primary"])

    # --- Subtitle ---
    add_text(
        slide, T.MARGIN_LEFT_IN, 4.16, 6.92, 0.85,
        "Evaluating episodic scene-graph retrieval and latent task-state compression across four tabletop manipulation benchmarks.",
        font=T.FONTS["sans"], size_pt=18, color_hex=pal["ink_muted"], line_spacing=1.35,
    )

    # --- Metadata strip with hairline rule ---
    add_rect(slide, T.MARGIN_LEFT_IN, 5.75, 7.90, 0.012, pal["border"], None)

    meta = [
        ("PALETTE", pal["name"], 1, 4),
        ("CANVAS / INK", f"{pal['canvas']}  ·  {pal['ink_primary']}", 5, 6),
        ("DATE", "December 2026", 7, 8),
    ]
    for label, val, c1, c2 in meta:
        add_text(
            slide, T.col_x(c1), 5.95, T.col_span_w(c1, c2), 0.24,
            label, font=T.FONTS["mono"], size_pt=12, color_hex=pal["ink_muted"], line_spacing=1.0,
        )
        add_text(
            slide, T.col_x(c1), 6.23, T.col_span_w(c1, c2), 0.34,
            val, font=T.FONTS["sans"], size_pt=14.5, bold=True, color_hex=pal["ink_secondary"], line_spacing=1.1,
        )

    # --- Bottom-right counter ---
    add_text(
        slide, T.col_x(11), T.FOOTNOTE_TOP_IN, T.col_span_w(11, 12), T.FOOTNOTE_H_IN,
        f"{idx:02d} / {total:02d}",
        font=T.FONTS["mono"], size_pt=14, color_hex=pal["ink_muted"],
        align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE,
    )


def main() -> Path:
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_pptx = out_dir / "palette_comparison.pptx"

    prs = Presentation()
    prs.slide_width = T.SLIDE_WIDTH
    prs.slide_height = T.SLIDE_HEIGHT

    for i, pal in enumerate(PALETTES, start=1):
        build_palette_slide(prs, pal, i, len(PALETTES))

    prs.save(str(out_pptx))
    print(f"Saved: {out_pptx} ({out_pptx.stat().st_size:,} bytes)")
    return out_pptx


if __name__ == "__main__":
    main()
