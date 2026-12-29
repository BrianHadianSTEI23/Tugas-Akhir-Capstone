"""
t20_s12_loss.py — Slide 12: Rincian Fungsi Loss Berkode Warna (Lampiran A.1).
Prediksi (Deep Pine) + SIGReg (Slate Steel) + IDM (Warm Ochre).
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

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


TERMS = [
    (
        "L_pred  (Deep Pine)",
        "pine_primary",
        "pine_tint_12",
        "Prediksi Dinamika Maju",
        [
            ("Menyelaraskan prediksi laten tingkat l terhadap target ", {}),
            ("EMA", {"bold": False}), (" dengan ", {}),
            ("stop-gradient", {"italic": True}),
            (" agar bebas ", {}), ("shortcut", {"italic": True}), (".", {}),
        ],
        "Bobot utama · stabil lintas horizon",
    ),
    (
        "λ₁ · L_SIGReg  (Slate Steel)",
        "slate_steel",
        "slate_tint_12",
        "Anti-Kolaps Representasi",
        [
            ("Mendorong penyebaran isotropik di ruang laten guna mencegah ", {}),
            ("slow-feature collapse", {"italic": True}),
            (" pada latar koridor statis.", {}),
        ],
        "Menjaga effective rank (erank) tinggi",
    ),
    (
        "λ₂ · L_IDM  (Warm Ochre)",
        "ochre_accent",
        "ochre_tint_12",
        "Kesadaran Aksi (IDM)",
        [
            ("Memaksa vektor laten menyimpan informasi gerak 2-DOF (v", {}),
            ("x", {"sub": True, "italic": True}), (", ω", {}),
            ("z", {"sub": True, "italic": True}), (") dari transisi bertetangga.", {}),
        ],
        "Target: galat NMSE pose −20%",
    ),
]


def build(prs, *, slide_num: int = 12, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="03 · Rincian Fungsi Loss (Lampiran A.1)",
        title="Tiga suku fungsi loss mencegah kolaps dan menjaga informasi gerak",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Color-coded master equation band
    ebox = T.grid_box(1, 12, 1.62, 1.18)
    add_hairline_card(slide, ebox, fill_key="ivory_card", border_key="border_strong", border_pt=1.0, rounded=True, corner_radius=0.04)

    etb = slide.shapes.add_textbox(Inches(ebox.left + 0.3), Inches(ebox.top + 0.14), Inches(ebox.width - 0.6), Inches(0.90))
    etf = etb.text_frame; etf.vertical_anchor = MSO_ANCHOR.MIDDLE
    add_rich_paragraph(
        etf.paragraphs[0],
        [
            ("L", {"font_key": "serif", "italic": True, "size_pt": 28, "bold": True, "color_key": "ink_primary"}),
            ("total", {"font_key": "serif", "sub": True, "size_pt": 15, "color_key": "ink_primary"}),
            ("   =   ", {"font_key": "serif", "size_pt": 26, "color_key": "ink_primary"}),
            ("L", {"font_key": "serif", "italic": True, "size_pt": 28, "bold": True, "color_key": "pine_primary"}),
            ("pred", {"font_key": "serif", "sub": True, "size_pt": 15, "color_key": "pine_deep"}),
            ("   +   λ₁ ", {"font_key": "serif", "size_pt": 25, "color_key": "ink_muted"}),
            ("L", {"font_key": "serif", "italic": True, "size_pt": 28, "bold": True, "color_key": "slate_steel"}),
            ("SIGReg", {"font_key": "serif", "sub": True, "size_pt": 15, "color_key": "slate_steel"}),
            ("   +   λ₂ ", {"font_key": "serif", "size_pt": 25, "color_key": "ink_muted"}),
            ("L", {"font_key": "serif", "italic": True, "size_pt": 28, "bold": True, "color_key": "ochre_accent"}),
            ("IDM", {"font_key": "serif", "sub": True, "size_pt": 15, "color_key": "ochre_accent"}),
        ],
        align=PP_ALIGN.CENTER,
        line_spacing=1.1,
    )

    # Three mapped annotation cards below
    spans = [(1, 4), (5, 8), (9, 12)]
    ctop, ch = 3.16, 3.06
    for (c1, c2), (lbl, acc, tint, title, segs, foot) in zip(spans, TERMS):
        box = T.grid_box(c1, c2, ctop, ch)
        add_hairline_card(slide, box, fill_key=tint, border_key=acc, border_pt=1.1, rounded=True, corner_radius=0.04)
        add_hairline_rule(slide, box.left, box.top, box.width, color_key=acc, height_pt=3.0)

        px = 0.22
        iw = box.width - 2 * px
        add_textbox(slide, T.Box(box.left + px, box.top + 0.22, iw, 0.26), lbl, font_key="mono", size_pt=12.5, bold=True, color_key=acc)
        add_textbox(slide, T.Box(box.left + px, box.top + 0.56, iw, 0.42), title, font_key="sans", size_pt=18, bold=True, color_key="ink_primary")

        btb = slide.shapes.add_textbox(Inches(box.left + px), Inches(box.top + 1.06), Inches(iw), Inches(1.24))
        btf = btb.text_frame; btf.word_wrap = True
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = Inches(0)
        add_rich_paragraph(btf.paragraphs[0], segs, default_size_pt=14.8, default_color_key="ink_secondary", line_spacing=1.28)

        add_hairline_rule(slide, box.left + px, box.bottom - 0.54, iw, color_key="border_strong", height_pt=0.7)
        add_textbox(slide, T.Box(box.left + px, box.bottom - 0.46, iw, 0.30), foot, font_key="mono", size_pt=11.5, color_key="ink_muted")

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Lampiran A.1 (Formulasi Pembelajaran Hierarkis H-JEPA) Proposal Tugas Akhir (13523093).",
    )
    return slide
