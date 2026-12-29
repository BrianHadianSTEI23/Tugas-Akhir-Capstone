"""
t20_s18_limitations.py — Slide 18: Keterbatasan & Analisis Risiko (Tabel IV.1).
Layout 2 kolom jujur: Risiko & Keterbatasan vs. Strategi Mitigasi.
"""

from __future__ import annotations

from pptx.util import Inches, Pt

import theme as T
from components import (
    add_hairline_card,
    add_hairline_rule,
    add_header,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


RISKS = [
    ("R1", "Celah Sim2Real Visual", "Perbedaan pencahayaan & tekstur koridor fisik ITB.", "Domain randomization agresif + kalibrasi kamera FPV."),
    ("R2", "Latensi Jetson Orin Nano", "Optimasi NMPC berpotensi melampaui batas 100 ms.", "Warm-start solver, kuantisasi FP16, & torch.compile."),
    ("R3", "Slow-Feature Collapse", "Encoder menghafal latar dinding statis.", "SIGReg + IDM regularization + pemantauan erank."),
    ("R4", "Confounding Data Offline", "Variabel tak teramati membiaskan efek kausal aksi.", "Protokol pengumpulan data acak terkontrol di MuJoCo."),
    ("R5", "Ketergantungan Integrasi Tim", "Antarmuka data PS–PL menuju FPGA KR260 Brian.", "Kontrak tensor baku sejak awal (eksekusi paralel)."),
]


def build(prs, *, slide_num: int = 18, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="05 · Keterbatasan & Risiko (Tabel IV.1)",
        title="Lima risiko teknis utama beserta rencana mitigasi terukur",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    lx = T.MARGIN_LEFT_IN
    lw = 5.82
    rx = lx + lw + 0.36
    rw = T.CONTENT_W_IN - lw - 0.36

    # Column header strips
    l_hdr = T.Box(lx, 1.58, lw, 0.36)
    add_hairline_card(slide, l_hdr, fill_key="crimson_tint_12", border_key="crimson_accent", border_pt=0.9, rounded=True, corner_radius=0.08)
    add_textbox(slide, T.Box(lx + 0.18, 1.62, lw - 0.3, 0.28), "RISIKO & KETERBATASAN", font_key="mono", size_pt=12.5, bold=True, color_key="crimson_deep")

    r_hdr = T.Box(rx, 1.58, rw, 0.36)
    add_hairline_card(slide, r_hdr, fill_key="pine_tint_12", border_key="pine_primary", border_pt=0.9, rounded=True, corner_radius=0.08)
    add_textbox(slide, T.Box(rx + 0.18, 1.62, rw - 0.3, 0.28), "STRATEGI MITIGASI", font_key="mono", size_pt=12.5, bold=True, color_key="pine_deep")

    y = 2.08
    step = 0.86
    for idx, (code, title, desc, mit) in enumerate(RISKS):
        if idx > 0:
            add_hairline_rule(slide, lx, y - 0.08, lw, color_key="border_hairline", height_pt=0.8)
            add_hairline_rule(slide, rx, y - 0.08, rw, color_key="border_hairline", height_pt=0.8)

        add_textbox(slide, T.Box(lx + 0.04, y + 0.02, 0.56, 0.26), code, font_key="mono", size_pt=13, bold=True, color_key="crimson_accent")
        add_textbox(slide, T.Box(lx + 0.62, y + 0.01, lw - 0.66, 0.28), title, font_key="sans", size_pt=15.5, bold=True, color_key="ink_primary")
        add_textbox(slide, T.Box(lx + 0.62, y + 0.31, lw - 0.66, 0.42), desc, font_key="sans", size_pt=13.8, color_key="ink_secondary", line_spacing=1.2)

        add_textbox(slide, T.Box(rx + 0.14, y + 0.10, rw - 0.22, 0.58), mit, font_key="sans", size_pt=14.5, color_key="ink_primary", line_spacing=1.25)
        y += step

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Bab IV.2 dan Tabel IV.1 (Identifikasi Risiko Pelaksanaan Tugas Akhir) Proposal TA 13523093.",
    )
    return slide
