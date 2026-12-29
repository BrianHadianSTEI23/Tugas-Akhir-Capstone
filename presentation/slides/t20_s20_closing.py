"""
t20_s20_closing.py — Slide 20: Penutup, Tanya Jawab, & Indeks Lampiran (Backup Slides).
"""

from __future__ import annotations

from pptx.util import Inches, Pt

import theme as T
from components import (
    add_hairline_card,
    add_hairline_rule,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


APPENDIX_ITEMS = [
    ("B1", "Lampiran A.1–A.2", "Formulasi matematis lengkap H-JEPA, penyelarasan horizon, & NMPC."),
    ("B2", "Lampiran A.3–A.4", "Detail persistence-gated residual reuse & definisi metrik evaluasi."),
    ("B3", "Lampiran B.1–B.2", "Perbandingan hyperparameter & spesifikasi baseline (E3–E4)."),
    ("B4", "Lampiran C.1–C.4", "Log uji pendahuluan: solver, kedalaman L, ruang biaya, & probe L4."),
]


def build(prs, *, slide_num: int = 20, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    # Left: Minimalist Q&A Hero Statement
    add_textbox(slide, T.grid_box(1, 6, 1.38, 0.28), "05 · PENUTUP & TANYA JAWAB", font_key="mono", size_pt=13.5, color_key="pine_deep")
    add_textbox(slide, T.grid_box(1, 6, 1.82, 1.35), "Terima kasih.\nSilakan ajukan pertanyaan.", font_key="sans", size_pt=30, bold=True, color_key="ink_primary", line_spacing=1.20)

    add_hairline_rule(slide, T.MARGIN_LEFT_IN, 3.44, 5.20, color_key="ochre_accent", height_pt=1.8)

    stb = slide.shapes.add_textbox(*T.grid_box(1, 6, 3.72, 1.30).as_inches())
    stf = stb.text_frame; stf.word_wrap = True
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = Inches(0)
    add_rich_paragraph(
        stf.paragraphs[0],
        [
            ("Proposal Tugas Akhir ini merancang navigasi visual ", {"color_key": "ink_secondary"}),
            ("map-free", {"italic": True, "color_key": "ink_secondary"}),
            (" berbasis H-JEPA tiga tingkat dan ", {"color_key": "ink_secondary"}),
            ("residual reuse", {"italic": True, "color_key": "ink_secondary"}),
            (" untuk eksekusi ", {"color_key": "ink_secondary"}),
            ("real-time", {"italic": True, "color_key": "ink_secondary"}),
            (" pada Hiwonder JetAuto.", {"color_key": "ink_secondary"}),
        ],
        default_font_key="serif",
        default_size_pt=16.0,
        line_spacing=1.34,
    )

    add_textbox(slide, T.grid_box(1, 6, 5.26, 0.24), "KONTAK & REPOSITORI", font_key="mono", size_pt=11.5, color_key="ink_muted")
    add_textbox(slide, T.grid_box(1, 6, 5.52, 0.56), "Karol Yangqian Poetracahya · NIM 13523093\nTeknik Informatika, STEI ITB · Desember 2026", font_key="sans", size_pt=14, bold=True, color_key="ink_secondary", line_spacing=1.3)

    # Right: Numbered Backup / Appendix Directory
    abox = T.grid_box(7, 12, 1.38, 4.74)
    add_hairline_card(slide, abox, fill_key="ivory_card", border_key="border_hairline", border_pt=1.0, rounded=True, corner_radius=0.03)
    add_hairline_rule(slide, abox.left, abox.top, abox.width, color_key="pine_primary", height_pt=3.0)

    px = 0.26
    iw = abox.width - 2 * px
    add_textbox(slide, T.Box(abox.left + px, abox.top + 0.24, iw, 0.26), "DIREKTORI SLIDE CADANGAN (LAMPIRAN)", font_key="mono", size_pt=12, bold=True, color_key="pine_deep")

    yc = abox.top + 0.72
    for idx, (code, ref, desc) in enumerate(APPENDIX_ITEMS):
        if idx > 0:
            add_hairline_rule(slide, abox.left + px, yc - 0.14, iw, color_key="border_hairline", height_pt=0.8)
        add_textbox(slide, T.Box(abox.left + px, yc + 0.02, 0.58, 0.26), code, font_key="mono", size_pt=13, bold=True, color_key="pine_primary")
        add_textbox(slide, T.Box(abox.left + px + 0.62, yc, iw - 0.62, 0.26), ref, font_key="sans", size_pt=15, bold=True, color_key="ink_primary")
        add_textbox(slide, T.Box(abox.left + px + 0.62, yc + 0.28, iw - 0.62, 0.48), desc, font_key="sans", size_pt=13.2, color_key="ink_secondary", line_spacing=1.22)
        yc += 0.98

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Rujukan lengkap: 13523093_Proposal_Capstone_Individu_signed.pdf · STEI ITB.",
    )
    return slide
