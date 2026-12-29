"""
t20_s03_overview.py — Slide 03: Ringkasan Eksekutif / 3 Pilar Penelitian.
Memetakan langsung 3 tujuan & target kuantitatif pada Bab I.3 Proposal TA.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR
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


PILLARS = [
    (
        "01",
        "pine_primary",
        "pine_tint_12",
        "Representasi Hierarkis FPV",
        [
            ("Pelatihan ", {}), ("offline", {"italic": True}),
            (" H-JEPA (L = 3, ViT-Tiny/16) dengan ", {}),
            ("domain randomization", {"italic": True}),
            (", SIGReg, dan fungsi ", {}), ("loss", {"italic": True}),
            (" IDM di MuJoCo.", {}),
        ],
        [("Target: ", {"bold": True}), ("ρₛ⁽³⁾ ≥ 0,70 · NMSE −20%", {"mono": True, "size_pt": 13.5, "color_key": "pine_deep"})],
    ),
    (
        "02",
        "slate_steel",
        "slate_tint_12",
        "Perencanaan Zero-Shot Multi-Rate",
        [
            ("NMPC hierarkis pada aksi 2-DOF ", {}), ("unicycle", {"italic": True}),
            (" (vₓ, ω_z) di koridor P ", {}), ("held-out", {"italic": True}),
            (" dengan tikungan buta dan objek bergerak.", {}),
        ],
        [("Target: ", {"bold": True}), ("SR & SPL unggul vs. baseline", {"mono": True, "size_pt": 13.0, "color_key": "slate_steel"})],
    ),
    (
        "03",
        "ochre_accent",
        "ochre_tint_12",
        "Optimasi Edge & Residual Reuse",
        [
            ("Eksekusi ", {}), ("real-time", {"italic": True}),
            (" pada Jetson Orin Nano 8 GB dilengkapi ", {}),
            ("persistence-gated residual reuse", {"italic": True}),
            (" untuk gangguan fisik.", {}),
        ],
        [("Target: ", {"bold": True}), ("Latensi real-time · 8 GB RAM", {"mono": True, "size_pt": 13.0, "color_key": "ink_secondary"})],
    ),
]


def build(prs, *, slide_num: int = 3, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="01 · Ringkasan Eksekutif",
        title="Tiga pilar sistem H-JEPA untuk navigasi otonom tanpa peta",
        title_size_pt=26,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    col_spans = [(1, 4), (5, 8), (9, 12)]
    card_top, card_h = 1.72, 4.48

    for (c1, c2), (num, accent_key, tint_key, heading, body_segs, target_segs) in zip(col_spans, PILLARS):
        box = T.grid_box(c1, c2, card_top, card_h)
        add_hairline_card(slide, box, fill_key="ivory_card", border_key="border_hairline", border_pt=1.0, rounded=True, corner_radius=0.03)

        # Subtle top accent bar (flat 3 pt)
        add_hairline_rule(slide, box.left, box.top, box.width, color_key=accent_key, height_pt=3.0)

        pad_x = 0.24
        inner_w = box.width - 2 * pad_x

        add_textbox(
            slide,
            T.Box(box.left + pad_x, box.top + 0.28, inner_w, 0.38),
            f"PILAR {num}",
            font_key="mono",
            size_pt=14,
            bold=True,
            color_key=accent_key,
        )

        add_textbox(
            slide,
            T.Box(box.left + pad_x, box.top + 0.72, inner_w, 0.74),
            heading,
            font_key="sans",
            size_pt=20.5,
            bold=True,
            color_key="ink_primary",
            line_spacing=1.18,
        )

        add_hairline_rule(slide, box.left + pad_x, box.top + 1.54, inner_w, color_key="border_hairline", height_pt=0.8)

        btb = slide.shapes.add_textbox(Inches(box.left + pad_x), Inches(box.top + 1.74), Inches(inner_w), Inches(1.62))
        btf = btb.text_frame
        btf.word_wrap = True
        btf.margin_left = btf.margin_right = btf.margin_top = btf.margin_bottom = Inches(0)
        # Render clean subscript for ωz in pillar 2
        if num == "02":
            segs = [
                ("NMPC hierarkis pada aksi 2-DOF ", {}), ("unicycle", {"italic": True}),
                (" (v", {}), ("x", {"sub": True, "italic": True}),
                (", ω", {}), ("z", {"sub": True, "italic": True}),
                (") di koridor P ", {}), ("held-out", {"italic": True}),
                (" dengan tikungan buta dan objek bergerak.", {}),
            ]
        else:
            segs = body_segs
        add_rich_paragraph(btf.paragraphs[0], segs, default_size_pt=16.5, default_color_key="ink_secondary", line_spacing=1.34)

        # Target strip at bottom of card (12% semantic tint)
        tbox = T.Box(box.left + pad_x, box.bottom - 0.86, inner_w, 0.60)
        add_hairline_card(slide, tbox, fill_key=tint_key, border_key=accent_key, border_pt=0.8, rounded=True, corner_radius=0.06)
        ttb = slide.shapes.add_textbox(Inches(tbox.left + 0.12), Inches(tbox.top + 0.04), Inches(tbox.width - 0.24), Inches(tbox.height - 0.08))
        ttf = ttb.text_frame
        ttf.word_wrap = True
        ttf.vertical_anchor = MSO_ANCHOR.MIDDLE
        ttf.margin_left = ttf.margin_right = ttf.margin_top = ttf.margin_bottom = Inches(0)
        add_rich_paragraph(ttf.paragraphs[0], target_segs, default_size_pt=13.5, default_color_key="ink_primary", line_spacing=1.15)

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Bab I.3 Proposal Tugas Akhir (13523093). Target keberhasilan diverifikasi pada E1–E6 (MuJoCo & koridor fisik).",
    )
    return slide
