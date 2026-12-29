"""
t20_s06_taxonomy.py — Slide 06: Taksonomi Literatur (2×2 Grid dengan Hairline Dividers).
Memetakan Bab II.1–II.4 Proposal TA.
"""

from __future__ import annotations

from pptx.util import Inches, Pt

import theme as T
from components import (
    add_hairline_rule,
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    add_vertical_rule,
    set_slide_bg,
)


QUADRANTS = [
    (
        "II.1 · KENDALI KLASIK & DOB",
        "slate_steel",
        "Navigasi Berbasis Peta & Reaktif",
        [("ROS 2 Nav2, DWA, IBVS, ", {}), ("disturbance observer", {"italic": True}), (" (DOB), dan ", {}), ("offset-free MPC", {"italic": True}), (".", {})],
        "Kuat: stabil & cepat (< 10 ms). Batas: gagal saat peta usang / tikungan buta.",
    ),
    (
        "II.2 · ACTION CHUNKING & VLA",
        "ochre_accent",
        "Policy Generatif Berbasis Demonstrasi",
        [("GC-ACT, ", {}), ("flow matching", {"italic": True}), (", dan model VLA (RT-2, OpenVLA, SmolVLA).", {})],
        "Kuat: gerak halus tanpa peta. Batas: biaya VRAM tinggi & minim penalaran jangka panjang.",
    ),
    (
        "II.3 · LATENT WORLD MODELS",
        "pine_primary",
        "Prediksi Laten & H-JEPA (Fokus TA)",
        [("LeWM, DINO-WM, dan H-JEPA hierarkis dengan SIGReg serta IDM ", {}), ("regularization", {"italic": True}), (".", {})],
        "Kuat: bebas kolaps & menyaring fitur statis. Peluang: validasi FPV di perangkat edge.",
    ),
    (
        "II.4 · KAUSAL & COUNTERFACTUAL",
        "crimson_accent",
        "Penalaran Gangguan & Residual Reuse",
        [("Evaluasi ", {}), ("interventional", {"italic": True}), (", ", {}), ("counterfactual", {"italic": True}), (", dan ", {}), ("persistence-gated residual reuse", {"italic": True}), (".", {})],
        "Kuat: koreksi gangguan fisik tanpa pelatihan ulang. Peluang: integrasi ringan ke NMPC.",
    ),
]


def build(prs, *, slide_num: int = 6, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="02 · Kajian Pustaka — Taksonomi",
        title="Empat aliran literatur menuju navigasi visual tanpa peta",
        title_size_pt=26,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Clean 2x2 cross-hairline dividers (zero heavy card boxes!)
    mid_x = T.SLIDE_W_IN / 2
    mid_y = 3.96
    add_hairline_rule(slide, T.MARGIN_LEFT_IN, mid_y, T.CONTENT_W_IN, color_key="border_strong", height_pt=0.9)
    add_vertical_rule(slide, mid_x, 1.62, 4.68, color_key="border_strong", width_pt=0.9)

    coords = [
        (T.MARGIN_LEFT_IN, 1.68),
        (mid_x + 0.34, 1.68),
        (T.MARGIN_LEFT_IN, mid_y + 0.28),
        (mid_x + 0.34, mid_y + 0.28),
    ]
    qw = (T.CONTENT_W_IN - 0.68) / 2
    qh = 2.04

    for (qx, qy), (kicker, acc, heading, desc_segs, note) in zip(coords, QUADRANTS):
        add_textbox(slide, T.Box(qx, qy, qw, 0.26), kicker, font_key="mono", size_pt=12.5, bold=True, color_key=acc)
        add_textbox(slide, T.Box(qx, qy + 0.30, qw, 0.42), heading, font_key="sans", size_pt=19, bold=True, color_key="ink_primary")

        dtb = slide.shapes.add_textbox(Inches(qx), Inches(qy + 0.78), Inches(qw), Inches(0.68))
        dtf = dtb.text_frame; dtf.word_wrap = True
        dtf.margin_left = dtf.margin_right = dtf.margin_top = dtf.margin_bottom = Inches(0)
        add_rich_paragraph(dtf.paragraphs[0], desc_segs, default_size_pt=15.5, default_color_key="ink_secondary", line_spacing=1.28)

        add_textbox(
            slide,
            T.Box(qx, qy + 1.50, qw, 0.50),
            note,
            font_key="sans",
            size_pt=13.5,
            color_key="ink_muted",
            line_spacing=1.22,
        )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Sintesis Bab II.1–II.4 Proposal Tugas Akhir (13523093).",
    )
    return slide
