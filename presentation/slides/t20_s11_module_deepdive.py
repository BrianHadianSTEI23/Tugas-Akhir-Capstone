"""
t20_s11_module_deepdive.py — Slide 11: Bedah Mendalam Modul (Lampiran A.3).
Kiri: SVG Persistence-Gated Residual Reuse. Kanan: 3 langkah logika algoritmik.
"""

from __future__ import annotations

from pathlib import Path
from pptx.util import Inches, Pt

import theme as T
from components import (
    add_hairline_rule,
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


def build(prs, *, residual_png: Path, slide_num: int = 11, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="03 · Bedah Modul (Lampiran A.3)",
        title="Persistence-gated residual reuse mengoreksi gangguan tanpa retraining",
        title_size_pt=24.5,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    slide.shapes.add_picture(
        str(residual_png),
        Inches(T.MARGIN_LEFT_IN),
        Inches(1.62),
        width=Inches(6.72),
        height=Inches(4.41),
    )

    rx = T.MARGIN_LEFT_IN + 7.06
    rw = T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - rx

    add_textbox(slide, T.Box(rx, 1.66, rw, 0.26), "LOGIKA 3 LANGKAH", font_key="mono", size_pt=13.5, bold=True, color_key="pine_deep")

    steps = [
        ("01", "Hitung residual satu langkah.", [
            ("Bandingkan laten aktual z", {}), ("t", {"sub": True, "italic": True}),
            (" terhadap prediksi nominal ẑ", {}), ("t", {"sub": True, "italic": True}),
            (" pada setiap siklus 10 Hz.", {}),
        ]),
        ("02", "Uji persistensi arah & magnitudo.", [
            ("Aktifkan gerbang hanya bila ", {}), ("cosine similarity", {"italic": True}),
            (" berurutan melampaui τ", {}), ("c", {"sub": True, "italic": True}),
            (" agar derau sesaat terabaikan.", {}),
        ]),
        ("03", "Suntikkan koreksi EMA ke NMPC.", [
            ("Geser prediksi horizon ", {}), ("rollout", {"italic": True}),
            (" dengan rata-rata bergerak residual tanpa mengubah bobot model.", {}),
        ]),
    ]

    yc = 2.08
    for idx, (num, lead, segs) in enumerate(steps):
        if idx > 0:
            add_hairline_rule(slide, rx, yc - 0.16, rw, color_key="border_hairline", height_pt=0.8)
        tb = slide.shapes.add_textbox(Inches(rx), Inches(yc), Inches(rw), Inches(1.20))
        tf = tb.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
        p1 = tf.paragraphs[0]; p1.space_after = Pt(4)
        add_rich_paragraph(p1, [
            (f"{num}  ", {"mono": True, "size_pt": 13.5, "color_key": "pine_primary"}),
            (lead, {"bold": True, "size_pt": 16.5, "color_key": "ink_primary"}),
        ], line_spacing=1.15)
        p2 = tf.add_paragraph()
        add_rich_paragraph(p2, segs, default_size_pt=14.8, default_color_key="ink_secondary", line_spacing=1.26)
        yc += 1.44

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Lampiran A.3 (Persistence-Gated Residual Reuse Berbasis CWM) Proposal TA 13523093.",
    )
    return slide
