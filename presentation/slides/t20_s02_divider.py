"""
t20_s02_divider.py — Slide 02: Pembatas Bagian (Minimalist Section Divider).
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches

import theme as T
from components import (
    add_hairline_rule,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


def build(prs, *, slide_num: int = 2, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    # Generous minimalist vertical offset
    num_tb = add_textbox(
        slide,
        T.grid_box(1, 3, 2.05, 0.90),
        "01",
        font_key="mono",
        size_pt=54,
        bold=False,
        color_key="pine_primary",
        line_spacing=1.0,
    )

    add_hairline_rule(slide, T.MARGIN_LEFT_IN, 3.08, 1.30, color_key="ochre_accent", height_pt=2.0)

    add_textbox(
        slide,
        T.grid_box(1, 10, 3.30, 0.85),
        "Pendahuluan",
        font_key="sans",
        size_pt=46,
        bold=True,
        color_key="ink_primary",
        line_spacing=1.1,
    )

    tb = slide.shapes.add_textbox(*T.grid_box(1, 8, 4.28, 0.90).as_inches())
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    add_rich_paragraph(
        tf.paragraphs[0],
        [
            ("Mengapa navigasi visual tanpa peta (", {"color_key": "ink_muted"}),
            ("map-free", {"italic": True, "color_key": "ink_muted"}),
            (") pada robot berdaya rendah membutuhkan representasi hierarkis bebas kolaps dan eksekusi ", {"color_key": "ink_muted"}),
            ("real-time", {"italic": True, "color_key": "ink_muted"}),
            (".", {"color_key": "ink_muted"}),
        ],
        default_font_key="serif",
        default_size_pt=21,
        line_spacing=1.35,
    )

    add_segmented_footer(slide, slide_num, total_slides)
    return slide
