"""
slide_01_cover.py — Editorial Cover / Title Slide.
Warm alabaster canvas, mixed bold-sans + serif title hierarchy, author metadata,
and subtle fine-line geometric accent inspired by Anthropic's Engineering/Research pages.
"""

from __future__ import annotations

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

import theme as T
from components import (
    _disable_shadow,
    add_hairline_rule,
    add_textbox,
    set_slide_bg,
)


def _add_geometric_accent(slide) -> None:
    """
    Minimalist fine-line geometric accent on the right third (cols 9-12).
    Flat concentric rounded frames and subtle crosshairs—zero gradients or shadows.
    """
    cx_left = 9.05
    cy_top = 1.65
    size = 3.55

    # Soft stone backdrop mat square
    mat = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(cx_left),
        Inches(cy_top),
        Inches(size),
        Inches(size),
    )
    mat.fill.solid()
    mat.fill.fore_color.rgb = T.COLORS["ivory_card"]
    mat.line.color.rgb = T.COLORS["border_hairline"]
    mat.line.width = Pt(1.0)
    _disable_shadow(mat)

    # Outer fine circle
    c1 = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx_left + 0.42),
        Inches(cy_top + 0.42),
        Inches(size - 0.84),
        Inches(size - 0.84),
    )
    c1.fill.background()
    c1.line.color.rgb = T.COLORS["border_strong"]
    c1.line.width = Pt(1.0)
    _disable_shadow(c1)

    # Inner pine-tinted circle (12% tint)
    c2 = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx_left + 0.92),
        Inches(cy_top + 0.92),
        Inches(size - 1.84),
        Inches(size - 1.84),
    )
    c2.fill.solid()
    c2.fill.fore_color.rgb = T.COLORS["pine_tint_12"]
    c2.line.color.rgb = T.COLORS["pine_primary"]
    c2.line.width = Pt(1.2)
    _disable_shadow(c2)

    # Center Deep Pine dot node
    dot = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx_left + size / 2 - 0.14),
        Inches(cy_top + size / 2 - 0.14),
        Inches(0.28),
        Inches(0.28),
    )
    dot.fill.solid()
    dot.fill.fore_color.rgb = T.COLORS["pine_primary"]
    dot.line.fill.background()
    _disable_shadow(dot)

    # Crisp horizontal and vertical hairline crosshairs
    add_hairline_rule(slide, cx_left + 0.15, cy_top + size / 2, size - 0.30, color_key="border_hairline", height_pt=0.8)
    v = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(cx_left + size / 2),
        Inches(cy_top + 0.15),
        Pt(0.8),
        Inches(size - 0.30),
    )
    v.fill.solid()
    v.fill.fore_color.rgb = T.COLORS["border_hairline"]
    v.line.fill.background()
    _disable_shadow(v)

    # Small orbital secondary node (Warm Ochre accent)
    orb = slide.shapes.add_shape(
        MSO_SHAPE.OVAL,
        Inches(cx_left + size - 0.56),
        Inches(cy_top + 0.98),
        Inches(0.18),
        Inches(0.18),
    )
    orb.fill.solid()
    orb.fill.fore_color.rgb = T.COLORS["ochre_accent"]
    orb.line.fill.background()
    _disable_shadow(orb)

    # Subtle mono figure coordinate label below graphic
    add_textbox(
        slide,
        T.Box(cx_left, cy_top + size + 0.14, size, 0.28),
        "IF4091 · CAPSTONE · CALIBRATION",
        font_key="mono",
        size_pt=12,
        color_key="ink_muted",
        align=PP_ALIGN.RIGHT,
        line_spacing=1.0,
    )


def build(prs, *, slide_num: int = 1, total_slides: int = 4):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    # Fine geometric accent on right
    _add_geometric_accent(slide)

    # Top-left monospace kicker
    kicker_tb = add_textbox(
        slide,
        T.grid_box(1, 8, 0.95, 0.28),
        "FINAL YEAR CAPSTONE  ·  ROBOTICS & EMBODIED AI",
        font_key="mono",
        size_pt=14,
        color_key="pine_deep",
        line_spacing=1.1,
    )
    for r in kicker_tb.text_frame.paragraphs[0].runs:
        r._r.get_or_add_rPr().set("spc", "60")

    # Refined editorial title (mixed Bold Sans lead + Regular Serif body clause)
    title_box = T.grid_box(1, 8, 1.55, 2.35)
    tb = slide.shapes.add_textbox(*title_box.as_inches())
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
    r1.font.color.rgb = T.COLORS["ink_primary"]

    r2 = p.add_run()
    r2.text = "for long-horizon robotic manipulation under partial observability."
    r2.font.name = T.FONTS["serif"]
    r2.font.size = Pt(31)
    r2.font.bold = False
    r2.font.color.rgb = T.COLORS["ink_primary"]

    # Concise subtitle (Sans, muted secondary)
    add_textbox(
        slide,
        T.grid_box(1, 7, 4.18, 0.85),
        "Evaluating episodic scene-graph retrieval and latent task-state compression across four tabletop manipulation benchmarks.",
        font_key="sans",
        size_pt=18,
        color_key="ink_muted",
        line_spacing=1.35,
    )

    # Bottom metadata strip with top hairline rule (mirrors Anthropic article metadata)
    add_hairline_rule(slide, T.MARGIN_LEFT_IN, 5.75, 7.90, color_key="border_hairline", height_pt=0.9)

    meta_items = [
        ("AUTHOR", "Karol  ·  135220XX", 1, 3),
        ("INSTITUTION", "Informatics, ITB", 4, 6),
        ("DATE", "December 2026", 7, 8),
    ]
    for label, value, c1, c2 in meta_items:
        add_textbox(
            slide,
            T.grid_box(c1, c2, 5.95, 0.26),
            label,
            font_key="mono",
            size_pt=12,
            color_key="ink_muted",
            line_spacing=1.0,
        )
        add_textbox(
            slide,
            T.grid_box(c1, c2, 6.23, 0.34),
            value,
            font_key="sans",
            size_pt=15,
            bold=True,
            color_key="ink_secondary",
            line_spacing=1.1,
        )

    # Subtle bottom-right slide index
    add_textbox(
        slide,
        T.grid_box(11, 12, T.FOOTNOTE_TOP_IN, T.FOOTNOTE_H_IN),
        f"{slide_num:02d} / {total_slides:02d}",
        font_key="mono",
        size_pt=14,
        color_key="ink_muted",
        align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE,
    )
    return slide
