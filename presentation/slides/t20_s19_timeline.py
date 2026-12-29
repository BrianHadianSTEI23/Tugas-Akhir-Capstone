"""
t20_s19_timeline.py — Slide 19: Linimasa Penelitian & Milestone (Gambar IV.1).
"""

from __future__ import annotations

from pathlib import Path
from pptx.util import Inches

import theme as T
from components import (
    add_hairline_card,
    add_header,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


def build(prs, *, gantt_png: Path, slide_num: int = 19, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="05 · Linimasa & Milestone (Gambar IV.1)",
        title="Rencana pelaksanaan 10 bulan menuju sidang akhir Juni 2027",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    mat = T.grid_box(1, 12, 1.62, 4.44)
    add_hairline_card(slide, mat, fill_key="ivory_canvas", border_key="border_hairline", border_pt=0.9, rounded=True, corner_radius=0.025)
    slide.shapes.add_picture(str(gantt_png), Inches(mat.left + 0.20), Inches(mat.top + 0.16), width=Inches(mat.width - 0.40))

    # Crisp bottom milestone strip
    add_textbox(
        slide,
        T.grid_box(1, 12, 6.18, 0.28),
        "◆  Des 2026: Sempro    ◆  Feb 2027: Model L=3 siap    ◆  Mar 2027: Lulus E3 MuJoCo    ◆  Mei 2027: Fisik E4–E6    ◆  Jun 2027: Sidang Akhir",
        font_key="mono",
        size_pt=10.5,
        color_key="ink_muted",
    )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Adaptasi Gambar IV.1 (Gantt chart rencana pelaksanaan September 2026–Juni 2027) Proposal TA 13523093.",
    )
    return slide
