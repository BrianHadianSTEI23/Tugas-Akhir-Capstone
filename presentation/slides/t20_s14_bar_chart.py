"""
t20_s14_bar_chart.py — Slide 14: Hasil Kuantitatif — Grafik Batang + Garis Acuan.
"""

from __future__ import annotations

from pathlib import Path
from pptx.util import Inches

import theme as T
from components import (
    add_hairline_card,
    add_hairline_rule,
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


def build(prs, *, bar_png: Path, slide_num: int = 14, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="04 · Hasil Sementara — Kedalaman Hierarki",
        title="Hierarki L = 3 melipatgandakan keberhasilan navigasi long-horizon",
        title_size_pt=24.5,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    mat = T.Box(T.MARGIN_LEFT_IN, 1.62, 7.50, 4.68)
    add_hairline_card(slide, mat, fill_key="ivory_canvas", border_key="border_hairline", border_pt=0.9, rounded=True, corner_radius=0.02)
    slide.shapes.add_picture(str(bar_png), Inches(mat.left + 0.14), Inches(mat.top + 0.18), width=Inches(mat.width - 0.28))

    sx = 8.48
    sw = T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - sx
    add_textbox(slide, T.Box(sx, 1.66, sw, 0.26), "TEMUAN UTAMA", font_key="mono", size_pt=13.5, bold=True, color_key="pine_deep")

    pts = [
        ("01", "Lompatan pada tugas panjang.", "L = 3 naik +40 pp dibanding model datar pada AntMaze."),
        ("02", "Tugas pendek tetap stabil.", "Peningkatan konsisten tanpa mengorbankan presisi lokal."),
        ("03", "Status: uji pendahuluan.", "Akan divalidasi ulang pada koridor P held-out (E3–E4)."),
    ]
    yc = 2.08
    for idx, (num, lead, body) in enumerate(pts):
        if idx > 0:
            add_hairline_rule(slide, sx, yc - 0.16, sw, color_key="border_hairline", height_pt=0.8)
        tb = slide.shapes.add_textbox(Inches(sx), Inches(yc), Inches(sw), Inches(1.16))
        tf = tb.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
        p1 = tf.paragraphs[0]
        add_rich_paragraph(p1, [
            (f"{num}  ", {"mono": True, "size_pt": 13.5, "color_key": "pine_primary"}),
            (lead, {"bold": True, "size_pt": 16.5, "color_key": "ink_primary"}),
        ], line_spacing=1.18)
        p2 = tf.add_paragraph()
        add_rich_paragraph(p2, [(body, {})], default_size_pt=15.5, default_color_key="ink_secondary", line_spacing=1.26)
        yc += 1.44

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Catatan: Angka ilustratif terkalibrasi merujuk pola replikasi Lampiran C (Gambar C.6 / Tabel C.2); ganti dengan log final E3–E4.",
    )
    return slide
