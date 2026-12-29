"""
t20_s05_bottleneck.py — Slide 05: Bottleneck Inti & Mode Kegagalan.
Gambar SVG besar + satu kartu callout Oxblood Crimson di bagian bawah.
"""

from __future__ import annotations

from pathlib import Path
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches

import theme as T
from components import (
    add_hairline_card,
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


def build(prs, *, bottleneck_png: Path, slide_num: int = 5, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="01 · Bottleneck Utama (Uji Pendahuluan)",
        title="Rekonstruksi piksel dan model datar gagal pada horizon panjang",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Large annotated SVG figure (760:405 -> 7.60" x 4.05" centered? Wait: full crisp width 8.50" x 4.53" or left/full)
    # Better: center cleanly at 10.60" wide? Let's keep height <= 4.10" so callout breathes nicely!
    fig_w = 7.72
    fig_h = fig_w * (405 / 760)  # 4.11"
    fig_left = (T.SLIDE_W_IN - fig_w) / 2
    slide.shapes.add_picture(
        str(bottleneck_png),
        Inches(fig_left),
        Inches(1.50),
        width=Inches(fig_w),
        height=Inches(fig_h),
    )

    # Single sharp Oxblood Crimson callout card below
    cbox = T.grid_box(1, 12, 5.76, 0.72)
    add_hairline_card(slide, cbox, fill_key="crimson_tint_12", border_key="crimson_accent", border_pt=1.2, rounded=True, corner_radius=0.05)

    # Left label + concise implication
    add_textbox(
        slide,
        T.Box(cbox.left + 0.24, cbox.top, 2.35, cbox.height),
        "IMPLIKASI DESAIN",
        font_key="mono",
        size_pt=13,
        bold=True,
        color_key="crimson_deep",
        valign=MSO_ANCHOR.MIDDLE,
    )
    ctb = slide.shapes.add_textbox(Inches(cbox.left + 2.55), Inches(cbox.top + 0.06), Inches(cbox.width - 2.80), Inches(cbox.height - 0.12))
    ctf = ctb.text_frame; ctf.word_wrap = True; ctf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = Inches(0)
    add_rich_paragraph(
        ctf.paragraphs[0],
        [
            ("Jangan memprediksi piksel mentah: ", {"bold": True, "color_key": "crimson_deep"}),
            ("gunakan ruang laten hierarkis H-JEPA (", {"color_key": "ink_primary"}),
            ("L = 3", {"italic": True, "color_key": "ink_primary"}),
            (") agar fitur statis berfrekuensi tinggi tersaring.", {"color_key": "ink_primary"}),
        ],
        default_size_pt=16.5,
        line_spacing=1.22,
    )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Hasil Uji Pendahuluan Lampiran C (Gambar C.2 Conv-VAE PSNR 22,71 dB & Gambar C.3 GRU drift H = 1–12).",
    )
    return slide
