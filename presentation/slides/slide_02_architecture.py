"""
slide_02_architecture.py — System Architecture Slide.
Embeds the crisp standalone SVG-rendered PNG diagram (zero raw python-pptx boxes/arrows)
with a 1-line action title and structured bottom figure caption.
"""

from __future__ import annotations

from pathlib import Path
from pptx.enum.text import MSO_ANCHOR
from pptx.util import Inches

import theme as T
from components import add_footer, add_header, add_textbox, set_slide_bg


def build(prs, *, diagram_png: Path, slide_num: int = 2, total_slides: int = 4):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="02 · System Architecture",
        title="A latent belief bottleneck decouples memory from 10 Hz control",
        title_size_pt=26,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Embedded SVG-rendered high-DPI PNG (exact 12.00" × 4.50" matching 1200×450 viewBox)
    img_top = 1.54
    img_w = 12.000
    img_h = 4.500
    slide.shapes.add_picture(
        str(diagram_png),
        Inches(T.MARGIN_LEFT_IN),
        Inches(img_top),
        width=Inches(img_w),
        height=Inches(img_h),
    )

    # Two-column Anthropic-style caption strip below figure ("FIGURE 1" mono left + sans desc right)
    cap_top = 6.17
    add_textbox(
        slide,
        T.Box(T.MARGIN_LEFT_IN, cap_top, 1.15, 0.44),
        "FIGURE 1",
        font_key="mono",
        size_pt=14,
        bold=False,
        color_key="ink_muted",
        valign=MSO_ANCHOR.TOP,
        line_spacing=1.2,
    )
    # Caption with proper OpenXML subscript for z_t
    cb = slide.shapes.add_textbox(
        Inches(T.MARGIN_LEFT_IN + 1.25),
        Inches(cap_top),
        Inches(T.CONTENT_W_IN - 1.25),
        Inches(0.48),
    )
    ctf = cb.text_frame
    ctf.word_wrap = True
    ctf.vertical_anchor = MSO_ANCHOR.TOP
    ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = Inches(0)
    cp = ctf.paragraphs[0]
    cp.line_spacing = 1.22
    from pptx.util import Pt
    for text_part, is_sub in [
        ("Three-stage pipeline combining a frozen VLM encoder, an episodic scene-graph memory updated via latent belief z", False),
        ("t", True),
        (", and a 16-step diffusion policy.", False),
    ]:
        rr = cp.add_run()
        rr.text = text_part
        rr.font.name = T.FONTS["sans"]
        rr.font.size = Pt(13.5)
        rr.font.color.rgb = T.COLORS["ink_muted"]
        if is_sub:
            rr.font.italic = True
            rr._r.get_or_add_rPr().set("baseline", "-25000")

    add_footer(
        slide,
        "Calibration example · Vector architecture rendered from assets/system_architecture.svg",
        slide_num,
        total_slides,
    )
    return slide
