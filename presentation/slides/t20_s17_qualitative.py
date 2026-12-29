"""
t20_s17_qualitative.py — Slide 17: Perbandingan Visual Kualitatif.
Layout 3 kolom tanpa bingkai berat (borderless) dengan header metrik tebal rata tengah.
"""

from __future__ import annotations

from pathlib import Path
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches

import theme as T
from components import (
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


def build(prs, *, qual_pngs: dict[str, Path], slide_num: int = 17, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="04 · Perbandingan Kualitatif",
        title="H-JEPA menavigasi memutar melewati tikungan buta tanpa peta global",
        title_size_pt=24.5,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    cols = [
        (1, 4, qual_pngs["qual_nav2"], "Nav2 (Peta Usang)", "SPL = 0,00 · Gagal", "crimson_accent",
         "Terhenti di penghalang baru karena rute global bergantung pada peta statis."),
        (5, 8, qual_pngs["qual_flat"], "Model Datar (L = 1)", "SPL = 0,41 · Memutar", "ochre_accent",
         "Kehilangan arah tujuan jauh di balik sudut sehingga lintasan berputar panjang."),
        (9, 12, qual_pngs["qual_hjepa"], "H-JEPA L = 3 (Usulan)", "SPL = 0,74 · Optimal", "pine_deep",
         "Abstraksi L3 memandu jalur memutar mulus menuju tujuan visual zero-shot."),
    ]

    for c1, c2, img_path, title, metric, acc, caption in cols:
        box = T.grid_box(c1, c2, 1.66, 4.68)

        # Centered bold metric header (borderless column aesthetic)
        add_textbox(slide, T.Box(box.left, 1.70, box.width, 0.34), title, font_key="sans", size_pt=17.5, bold=True, color_key="ink_primary", align=PP_ALIGN.CENTER)
        add_textbox(slide, T.Box(box.left, 2.04, box.width, 0.28), metric, font_key="mono", size_pt=13, bold=True, color_key=acc, align=PP_ALIGN.CENTER)

        # Clean visual thumbnail (320:240 = 4:3 -> 3.88" × 2.91")
        iw = box.width
        ih = iw * 0.75
        slide.shapes.add_picture(str(img_path), Inches(box.left), Inches(2.44), width=Inches(iw), height=Inches(ih))

        # Crisp centered explanation below image
        ctb = slide.shapes.add_textbox(Inches(box.left + 0.08), Inches(2.44 + ih + 0.16), Inches(iw - 0.16), Inches(0.84))
        ctf = ctb.text_frame; ctf.word_wrap = True
        ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = Inches(0)
        add_rich_paragraph(
            ctf.paragraphs[0],
            [(caption, {})],
            default_size_pt=13.8,
            default_color_key="ink_secondary",
            line_spacing=1.28,
            align=PP_ALIGN.CENTER,
        )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Ilustrasi skema denah koridor P (Gambar III.2). Ganti gambar SVG di atas dengan tangkapan layar rollout MuJoCo / JetAuto saat E3–E4.",
    )
    return slide
