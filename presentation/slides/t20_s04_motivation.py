"""
t20_s04_motivation.py — Slide 04: Motivasi & Rumusan Masalah.
Kiri: diagram SVG ketegangan koridor P (tikungan buta 90°). Kanan: framing masalah ringkas.
"""

from __future__ import annotations

from pathlib import Path
from pptx.enum.text import MSO_ANCHOR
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


def build(prs, *, tension_png: Path, slide_num: int = 4, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="01 · Latar Belakang Masalah",
        title="Kendali klasik terhenti saat peta usang atau tujuan tak terlihat",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Left visual tension diagram (6.65" × 4.57" matching 640:440 aspect ratio)
    slide.shapes.add_picture(
        str(tension_png),
        Inches(T.MARGIN_LEFT_IN),
        Inches(1.62),
        width=Inches(6.65),
        height=Inches(4.57),
    )

    # Right concise problem framing
    rx = T.MARGIN_LEFT_IN + 7.00
    rw = T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - rx

    add_textbox(slide, T.Box(rx, 1.66, rw, 0.26), "AKAR KETEGANGAN", font_key="mono", size_pt=14, color_key="crimson_accent")

    points = [
        ("01", "Ketergantungan peta statis.", [
            ("Nav2 memakai ", {}), ("occupancy grid map", {"italic": True}),
            (" statis sehingga gagal saat jalur tertutup penghalang baru.", {}),
        ]),
        ("02", "Perencanaan lokal myopic.", [
            ("DWA dan IBVS berhorizon < 1 detik; gagal di tikungan buta 90° tanpa peta global.", {}),
        ]),
        ("03", "Batas perangkat edge.", [
            ("VLA besar menuntut VRAM tinggi di luar anggaran Jetson Orin Nano 8 GB.", {}),
        ]),
    ]

    yc = 2.08
    for idx, (num, lead, segs) in enumerate(points):
        if idx > 0:
            add_hairline_rule(slide, rx, yc - 0.18, rw, color_key="border_hairline", height_pt=0.8)
        tb = slide.shapes.add_textbox(Inches(rx), Inches(yc), Inches(rw), Inches(1.12))
        tf = tb.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
        p1 = tf.paragraphs[0]; p1.space_after = Pt(4)
        add_rich_paragraph(p1, [
            (f"{num}  ", {"mono": True, "size_pt": 13.5, "color_key": "crimson_accent"}),
            (lead, {"bold": True, "size_pt": 17, "color_key": "ink_primary"}),
        ], line_spacing=1.15)
        p2 = tf.add_paragraph()
        add_rich_paragraph(p2, segs, default_size_pt=15.0, default_color_key="ink_secondary", line_spacing=1.26)
        yc += 1.44

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Bab II.1 Proposal Tugas Akhir (Macenski dkk., 2020; Fox dkk., 1997; Chaumette & Hutchinson, 2006).",
    )
    return slide
