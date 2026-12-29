"""
t20_s08_rqs.py — Slide 08: Pertanyaan Penelitian → Hipotesis → Metrik (3 Baris Terstruktur).
Memetakan Bab I.2 dan I.3 Proposal TA secara langsung.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches, Pt

import theme as T
from components import (
    add_hairline_card,
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


ROWS = [
    (
        "RM 1",
        "pine_primary",
        "pine_tint_12",
        "Sejauh mana representasi hierarkis FPV tahan terhadap perubahan tampilan dan transisi sim2real?",
        "DR + SIGReg + IDM menyaring fitur statis dan menjaga struktur jarak koridor.",
        [("ρ", {"italic": True}), ("S", {"sub": True, "italic": True}), ("⁽³⁾ ≥ 0,70\nNMSE −20% vs. non-IDM", {})],
    ),
    (
        "RM 2",
        "slate_steel",
        "slate_tint_12",
        "Seberapa efektif perencanaan berbasis representasi pada koridor baru dengan tikungan buta & gangguan?",
        "NMPC multi-rate (L = 3) mengungguli baseline datar pada navigasi zero-shot.",
        [("SR & SPL unggul\nvs. GC-ACT, LeWM, HWM", {})],
    ),
    (
        "RM 3",
        "ochre_accent",
        "ochre_tint_12",
        "Dapatkah perencanaan berjalan real-time di Jetson Orin Nano dan adaptif saat dinamika berubah?",
        "Warm-start + persistence-gated residual reuse menjaga latensi dan stabilitas.",
        [("Memori < 8 GB\nOperasi normal tak turun", {})],
    ),
]


def build(prs, *, slide_num: int = 8, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="02 · Pertanyaan Penelitian & Hipotesis",
        title="Tiga rumusan masalah dipetakan ke hipotesis dan metrik terukur",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Column labels
    c_rm = (T.MARGIN_LEFT_IN, 4.30)
    c_hyp = (T.MARGIN_LEFT_IN + 4.55, 4.05)
    c_met = (T.MARGIN_LEFT_IN + 8.85, 3.15)

    for (lx, lw), label in [(c_rm, "PERTANYAAN PENELITIAN (I.2)"), (c_hyp, "HIPOTESIS DESAIN"), (c_met, "METRIK & TARGET (I.3)")]:
        add_textbox(slide, T.Box(lx, 1.56, lw, 0.24), label, font_key="mono", size_pt=12, bold=True, color_key="ink_muted")

    y = 1.92
    rh = 1.32
    gap = 0.20

    for code, acc, tint, rq_txt, hyp_txt, met_segs in ROWS:
        # Left RM card
        rbox = T.Box(c_rm[0], y, c_rm[1], rh)
        add_hairline_card(slide, rbox, fill_key="ivory_card", border_key="border_hairline", border_pt=0.9, rounded=True, corner_radius=0.04)
        add_textbox(slide, T.Box(rbox.left + 0.18, rbox.top + 0.16, 1.0, 0.24), code, font_key="mono", size_pt=13, bold=True, color_key=acc)
        add_textbox(slide, T.Box(rbox.left + 0.18, rbox.top + 0.44, rbox.width - 0.34, 0.78), rq_txt, font_key="sans", size_pt=14.2, color_key="ink_primary", line_spacing=1.24)

        # Connector arrow 1
        add_textbox(slide, T.Box(c_rm[0] + c_rm[1], y, 0.25, rh), "→", font_key="sans", size_pt=18, color_key="ink_dim", valign=MSO_ANCHOR.MIDDLE, align=1)

        # Middle Hypothesis card
        hbox = T.Box(c_hyp[0], y, c_hyp[1], rh)
        add_hairline_card(slide, hbox, fill_key="paper_white", border_key="border_hairline", border_pt=0.9, rounded=True, corner_radius=0.04)
        add_textbox(slide, T.Box(hbox.left + 0.20, hbox.top + 0.14, hbox.width - 0.36, hbox.height - 0.28), hyp_txt, font_key="sans", size_pt=14.5, color_key="ink_secondary", valign=MSO_ANCHOR.MIDDLE, line_spacing=1.28)

        # Connector arrow 2
        add_textbox(slide, T.Box(c_hyp[0] + c_hyp[1], y, 0.25, rh), "→", font_key="sans", size_pt=18, color_key="ink_dim", valign=MSO_ANCHOR.MIDDLE, align=1)

        # Right Metric card (tinted)
        mbox = T.Box(c_met[0], y, c_met[1], rh)
        add_hairline_card(slide, mbox, fill_key=tint, border_key=acc, border_pt=1.0, rounded=True, corner_radius=0.04)
        mtb = slide.shapes.add_textbox(Inches(mbox.left + 0.18), Inches(mbox.top + 0.12), Inches(mbox.width - 0.32), Inches(mbox.height - 0.24))
        mtf = mtb.text_frame; mtf.word_wrap = True; mtf.vertical_anchor = MSO_ANCHOR.MIDDLE
        mtf.margin_left = mtf.margin_right = mtf.margin_top = mtf.margin_bottom = Inches(0)
        add_rich_paragraph(mtf.paragraphs[0], met_segs, default_font_key="mono", default_size_pt=13.5, default_color_key="ink_primary", line_spacing=1.35)

        y += rh + gap

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Bab I.2 (Rumusan Masalah) dan Bab I.3 (Tujuan & Ukuran Keberhasilan) Proposal TA 13523093.",
    )
    return slide
