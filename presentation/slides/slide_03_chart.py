"""
slide_03_chart.py — Quantitative Chart + Synthesis Slide.
Left ~62% = Matplotlib chart generated via plot_style.py (hatched baseline vs. clay accent bar).
Right ~35% = 3 concise bold-lead synthesis points separated by subtle hairline rules.
"""

from __future__ import annotations

from pathlib import Path
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

import theme as T
from components import (
    add_footer,
    add_hairline_card,
    add_hairline_rule,
    add_header,
    add_textbox,
    set_slide_bg,
)


SYNTHESIS_POINTS = [
    (
        "01",
        "Largest gains on occlusion.",
        "+22 pp on nested sorting where wrist views lose the target.",
    ),
    (
        "02",
        "Tighter run variance.",
        "Seed-to-seed error bars drop from ±5.8% to ±3.1%.",
    ),
    (
        "03",
        "Zero latency penalty.",
        "Async graph lookup keeps control loop at 10 Hz.",
    ),
]


def build(prs, *, chart_png: Path, slide_num: int = 3, total_slides: int = 4):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="03 · Empirical Evaluation",
        title="Episodic memory raises long-horizon success by +18 pp",
        title_size_pt=26,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Left ~62%: x=0.667", w=7.44" framed gently in an ivory hairline mat
    mat_box = T.Box(T.MARGIN_LEFT_IN, 1.62, 7.44, 4.78)
    add_hairline_card(
        slide,
        mat_box,
        fill_key="ivory_canvas",
        border_key="border_hairline",
        border_pt=0.9,
        rounded=True,
        corner_radius=0.02,
    )
    slide.shapes.add_picture(
        str(chart_png),
        Inches(mat_box.left + 0.14),
        Inches(mat_box.top + 0.24),
        width=Inches(mat_box.width - 0.28),
    )

    # Right ~35%: x=8.42", w=4.247" — 3 crisp bold-lead synthesis points
    syn_left = 8.42
    syn_w = T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - syn_left

    add_textbox(
        slide,
        T.Box(syn_left, 1.66, syn_w, 0.26),
        "KEY TAKEAWAYS",
        font_key="mono",
        size_pt=14,
        color_key="pine_deep",
        line_spacing=1.05,
    )

    y_cursor = 2.08
    row_gap = 1.50
    for idx, (num, lead, body) in enumerate(SYNTHESIS_POINTS):
        if idx > 0:
            add_hairline_rule(slide, syn_left, y_cursor - 0.18, syn_w, color_key="border_hairline", height_pt=0.8)

        tb = slide.shapes.add_textbox(Inches(syn_left), Inches(y_cursor), Inches(syn_w), Inches(1.18))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.TOP
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)

        p_head = tf.paragraphs[0]
        p_head.space_after = Pt(4)
        p_head.line_spacing = 1.15
        rn = p_head.add_run()
        rn.text = f"{num}  "
        rn.font.name = T.FONTS["mono"]
        rn.font.size = Pt(14)
        rn.font.color.rgb = T.COLORS["pine_primary"]

        rl = p_head.add_run()
        rl.text = lead
        rl.font.name = T.FONTS["sans"]
        rl.font.size = Pt(18)
        rl.font.bold = True
        rl.font.color.rgb = T.COLORS["ink_primary"]

        p_txt = tf.add_paragraph()
        p_txt.line_spacing = 1.28
        rb = p_txt.add_run()
        rb.text = body
        rb.font.name = T.FONTS["sans"]
        rb.font.size = Pt(18)
        rb.font.bold = False
        rb.font.color.rgb = T.COLORS["ink_secondary"]

        y_cursor += row_gap

    add_footer(
        slide,
        "Illustrative calibration benchmark (n = 50 rollouts × 3 seeds). Error bars show ±1 SD.",
        slide_num,
        total_slides,
    )
    return slide
