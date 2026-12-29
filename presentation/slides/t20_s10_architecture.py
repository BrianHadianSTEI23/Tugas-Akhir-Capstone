"""
t20_s10_architecture.py — Slide 10: Gambaran Umum Arsitektur Sistem (Gambar III.1).
Diagram SVG penuh lebar + caption dua kolom GAMBAR 1.
"""

from __future__ import annotations

from pathlib import Path
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches

import theme as T
from components import (
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


def build(prs, *, hjepa_arch_png: Path, slide_num: int = 10, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="03 · Arsitektur Sistem (Gambar III.1)",
        title="H-JEPA tiga tingkat memadukan perencanaan lambat dan kendali 10 Hz",
        title_size_pt=24.5,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Full width 12.00" × 4.32" matching 1200×432 viewBox
    slide.shapes.add_picture(
        str(hjepa_arch_png),
        Inches(T.MARGIN_LEFT_IN),
        Inches(1.52),
        width=Inches(12.00),
        height=Inches(4.32),
    )

    # Clean two-column figure caption
    add_textbox(slide, T.Box(T.MARGIN_LEFT_IN, 5.98, 1.25, 0.36), "GAMBAR 1", font_key="mono", size_pt=13.5, color_key="ink_muted")
    cb = slide.shapes.add_textbox(Inches(T.MARGIN_LEFT_IN + 1.32), Inches(5.98), Inches(T.CONTENT_W_IN - 1.32), Inches(0.46))
    ctf = cb.text_frame; ctf.word_wrap = True
    ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = Inches(0)
    add_rich_paragraph(
        ctf.paragraphs[0],
        [
            ("Pelatihan ", {}), ("offline", {"italic": True}),
            (" H-JEPA (L = 3) dan eksekusi kalang tertutup JetAuto dengan koreksi residual r", {}),
            ("t", {"sub": True, "italic": True}),
            (" secara ", {}), ("real-time", {"italic": True}), (".", {}),
        ],
        default_size_pt=13.5,
        default_color_key="ink_muted",
        line_spacing=1.2,
    )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Adaptasi Gambar III.1 & Tabel III.1 Proposal Tugas Akhir (13523093).",
    )
    return slide
