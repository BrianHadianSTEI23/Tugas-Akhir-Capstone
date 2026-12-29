"""
t20_s01_cover.py — Slide 01: Sampul / Judul (Editorial Hero Layout).
Konten disesuaikan dengan Proposal TA Capstone 13523093 (H-JEPA pada JetAuto).
"""

from __future__ import annotations

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

import theme as T
from components import (
    _disable_shadow,
    add_hairline_rule,
    add_rich_paragraph,
    add_textbox,
    set_slide_bg,
)


def _add_geometric_accent(slide) -> None:
    cx_left, cy_top, size = 9.05, 1.62, 3.55

    mat = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx_left), Inches(cy_top), Inches(size), Inches(size))
    mat.fill.solid(); mat.fill.fore_color.rgb = T.COLORS["ivory_card"]
    mat.line.color.rgb = T.COLORS["border_hairline"]; mat.line.width = Pt(1.0)
    _disable_shadow(mat)

    c1 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx_left + 0.42), Inches(cy_top + 0.42), Inches(size - 0.84), Inches(size - 0.84))
    c1.fill.background(); c1.line.color.rgb = T.COLORS["border_strong"]; c1.line.width = Pt(1.0)
    _disable_shadow(c1)

    c2 = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx_left + 0.92), Inches(cy_top + 0.92), Inches(size - 1.84), Inches(size - 1.84))
    c2.fill.solid(); c2.fill.fore_color.rgb = T.COLORS["pine_tint_12"]
    c2.line.color.rgb = T.COLORS["pine_primary"]; c2.line.width = Pt(1.25)
    _disable_shadow(c2)

    dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx_left + size / 2 - 0.14), Inches(cy_top + size / 2 - 0.14), Inches(0.28), Inches(0.28))
    dot.fill.solid(); dot.fill.fore_color.rgb = T.COLORS["pine_primary"]; dot.line.fill.background()
    _disable_shadow(dot)

    add_hairline_rule(slide, cx_left + 0.15, cy_top + size / 2, size - 0.30, color_key="border_hairline", height_pt=0.8)
    v = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(cx_left + size / 2), Inches(cy_top + 0.15), Pt(0.8), Inches(size - 0.30))
    v.fill.solid(); v.fill.fore_color.rgb = T.COLORS["border_hairline"]; v.line.fill.background()
    _disable_shadow(v)

    orb = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx_left + size - 0.56), Inches(cy_top + 0.98), Inches(0.18), Inches(0.18))
    orb.fill.solid(); orb.fill.fore_color.rgb = T.COLORS["ochre_accent"]; orb.line.fill.background()
    _disable_shadow(orb)

    add_textbox(
        slide,
        T.Box(cx_left, cy_top + size + 0.14, size, 0.28),
        "IF4091 · PROPOSAL TA · STEI ITB",
        font_key="mono",
        size_pt=12,
        color_key="ink_muted",
        align=PP_ALIGN.RIGHT,
        line_spacing=1.0,
    )


def build(prs, *, slide_num: int = 1, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])
    _add_geometric_accent(slide)

    ktb = add_textbox(
        slide,
        T.grid_box(1, 8, 0.92, 0.28),
        "PROPOSAL TUGAS AKHIR CAPSTONE  ·  DESEMBER 2026",
        font_key="mono",
        size_pt=13.5,
        color_key="pine_deep",
        line_spacing=1.1,
    )
    for r in ktb.text_frame.paragraphs[0].runs:
        r._r.get_or_add_rPr().set("spc", "55")

    tb = slide.shapes.add_textbox(*T.grid_box(1, 8, 1.48, 2.55).as_inches())
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    add_rich_paragraph(
        tf.paragraphs[0],
        [
            ("Navigasi Visual\n", {"font_key": "sans", "size_pt": 40, "bold": True, "color_key": "ink_primary"}),
            ("Long-Horizon ", {"font_key": "sans", "size_pt": 36, "bold": True, "italic": True, "color_key": "ink_primary"}),
            ("Tanpa Peta\n", {"font_key": "sans", "size_pt": 36, "bold": True, "color_key": "ink_primary"}),
            ("berbasis H-JEPA tiga tingkat di perangkat ", {"font_key": "serif", "size_pt": 27, "color_key": "ink_primary"}),
            ("edge ", {"font_key": "serif", "size_pt": 27, "italic": True, "color_key": "ink_primary"}),
            ("pada Hiwonder JetAuto.", {"font_key": "serif", "size_pt": 27, "color_key": "ink_primary"}),
        ],
        line_spacing=1.16,
    )

    sub_tb = slide.shapes.add_textbox(*T.grid_box(1, 7, 4.22, 0.85).as_inches())
    stf = sub_tb.text_frame
    stf.word_wrap = True
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = Inches(0)
    add_rich_paragraph(
        stf.paragraphs[0],
        [
            ("Perancangan, optimasi pada Jetson Orin Nano 8 GB, dan validasi kalang tertutup dengan ", {"color_key": "ink_muted"}),
            ("persistence-gated residual reuse", {"italic": True, "color_key": "ink_muted"}),
            (".", {"color_key": "ink_muted"}),
        ],
        default_size_pt=17.5,
        line_spacing=1.35,
    )

    add_hairline_rule(slide, T.MARGIN_LEFT_IN, 5.56, 7.90, color_key="border_hairline", height_pt=0.9)

    for label, value, x_left, w_box in [
        ("PENYUSUN", "Karol Yangqian P. · 13523093", T.MARGIN_LEFT_IN, 2.75),
        ("PEMBIMBING", "R. Annur, Ph.D. · A. Bayuwindra, Ph.D.", T.MARGIN_LEFT_IN + 2.95, 3.05),
        ("REKAN TIM", "Brian Albar H. (KR260)", T.MARGIN_LEFT_IN + 6.18, 1.95),
    ]:
        add_textbox(slide, T.Box(x_left, 5.76, w_box, 0.24), label, font_key="mono", size_pt=11.5, color_key="ink_muted")
        add_textbox(slide, T.Box(x_left, 6.02, w_box, 0.36), value, font_key="sans", size_pt=13.0, bold=True, color_key="ink_secondary", line_spacing=1.15)

    add_textbox(
        slide,
        T.Box(T.MARGIN_LEFT_IN, 6.56, 9.8, 0.26),
        "Program Studi Teknik Informatika · Sekolah Teknik Elektro dan Informatika · Institut Teknologi Bandung",
        font_key="sans",
        size_pt=12,
        color_key="ink_muted",
    )
    add_textbox(
        slide,
        T.Box(T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - 1.15, 6.84, 1.15, 0.34),
        f"{slide_num:02d} / {total_slides:02d}",
        font_key="mono",
        size_pt=12.5,
        color_key="ink_muted",
        align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE,
    )
    return slide
