"""
components.py — Reusable python-pptx layout primitives following DESIGN.md.
Every shape is flat (zero drop shadows, zero gradients, zero 3D effects).
"""

from __future__ import annotations

from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.slide import Slide
from pptx.util import Inches, Pt

import theme as T


def _disable_shadow(shape) -> None:
    """Explicitly strip any preset theme shadow from a shape."""
    shape.shadow.inherit = False
    spPr = shape._element.find(qn("p:spPr"))
    if spPr is None:
        return
    effectLst = spPr.find(qn("a:effectLst"))
    if effectLst is not None:
        spPr.remove(effectLst)
    spPr.append(OxmlElement("a:effectLst"))


def set_slide_bg(slide: Slide, color_hex: str | None = None) -> None:
    """Set flat solid background fill on a slide (defaults to ivory canvas #FAF9F5)."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = T.hex_to_rgb(color_hex or T.HEX["ivory_canvas"])


def add_hairline_rule(
    slide: Slide,
    left_in: float,
    top_in: float,
    width_in: float,
    *,
    color_key: str = "border_hairline",
    height_pt: float = 0.9,
):
    """Draw a crisp flat horizontal hairline divider (no shadow, no rounded caps)."""
    rect = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(left_in),
        Inches(top_in),
        Inches(width_in),
        Pt(height_pt),
    )
    rect.fill.solid()
    rect.fill.fore_color.rgb = T.COLORS[color_key]
    rect.line.fill.background()
    _disable_shadow(rect)
    return rect


def add_vertical_rule(
    slide: Slide,
    left_in: float,
    top_in: float,
    height_in: float,
    *,
    color_key: str = "border_hairline",
    width_pt: float = 0.9,
):
    """Draw a crisp flat vertical hairline divider."""
    rect = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(left_in),
        Inches(top_in),
        Pt(width_pt),
        Inches(height_in),
    )
    rect.fill.solid()
    rect.fill.fore_color.rgb = T.COLORS[color_key]
    rect.line.fill.background()
    _disable_shadow(rect)
    return rect


def add_hairline_card(
    slide: Slide,
    box: T.Box,
    *,
    fill_key: str = "ivory_card",
    border_key: str = "border_hairline",
    border_pt: float = 1.0,
    rounded: bool = True,
    corner_radius: float = 0.035,
):
    """Flat hairline-bordered container card with zero shadow."""
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    card = slide.shapes.add_shape(shape_type, *box.as_inches())
    if rounded and len(card.adjustments) > 0:
        card.adjustments[0] = corner_radius
    card.fill.solid()
    card.fill.fore_color.rgb = T.COLORS[fill_key]
    if border_key:
        card.line.color.rgb = T.COLORS[border_key]
        card.line.width = Pt(border_pt)
    else:
        card.line.fill.background()
    _disable_shadow(card)
    return card


def add_textbox(
    slide: Slide,
    box: T.Box,
    text: str,
    *,
    font_key: str = "sans",
    size_pt: float | None = None,
    bold: bool = False,
    italic: bool = False,
    color_key: str = "ink_primary",
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    line_spacing: float = 1.25,
    word_wrap: bool = True,
    margin_lr_in: float = 0.0,
    margin_tb_in: float = 0.0,
):
    """Add a clean, natively editable textbox with explicit typography tokens."""
    tb = slide.shapes.add_textbox(*box.as_inches())
    tf = tb.text_frame
    tf.word_wrap = word_wrap
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin_lr_in)
    tf.margin_right = Inches(margin_lr_in)
    tf.margin_top = Inches(margin_tb_in)
    tf.margin_bottom = Inches(margin_tb_in)

    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    run = p.add_run()
    run.text = text
    run.font.name = T.FONTS[font_key]
    run.font.size = Pt(size_pt) if size_pt is not None else T.TYPE_SCALE["body"]
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = T.COLORS[color_key]
    return tb


def add_header(
    slide: Slide,
    kicker: str,
    title: str,
    *,
    title_size_pt: float = 28,
    include_rule: bool = True,
    rule_y_in: float | None = None,
    title_height_in: float = 0.62,
):
    """
    Standard top-left uppercase monospace kicker + action title + optional hairline rule.
    Supports both 1-line and 2-line action titles.
    """
    # Monospace uppercase kicker
    kicker_box = T.grid_box(1, 10, T.HEADER_TOP_IN, T.KICKER_H_IN)
    kb = add_textbox(
        slide,
        kicker_box,
        kicker.upper(),
        font_key="mono",
        size_pt=14,
        bold=False,
        color_key="ink_muted",
        line_spacing=1.1,
    )
    # Apply slight letter spacing via XML spc attribute (+60 = +0.6pt)
    for r in kb.text_frame.paragraphs[0].runs:
        rPr = r._r.get_or_add_rPr()
        rPr.set("spc", "60")

    # Action title (Bold Sans)
    title_box = T.grid_box(1, 12, T.TITLE_TOP_IN, title_height_in)
    add_textbox(
        slide,
        title_box,
        title,
        font_key="sans",
        size_pt=title_size_pt,
        bold=True,
        color_key="ink_primary",
        line_spacing=1.14,
    )

    if include_rule:
        y = rule_y_in if rule_y_in is not None else T.HEADER_RULE_Y_IN
        add_hairline_rule(slide, T.MARGIN_LEFT_IN, y, T.CONTENT_W_IN, color_key="border_hairline", height_pt=0.9)


def add_footer(
    slide: Slide,
    source_text: str,
    slide_num: int,
    total_slides: int,
    *,
    show_rule: bool = True,
):
    """Bottom-left source/footnote zone + bottom-right monospace slide counter."""
    if show_rule:
        add_hairline_rule(
            slide,
            T.MARGIN_LEFT_IN,
            T.FOOTNOTE_TOP_IN - 0.11,
            T.CONTENT_W_IN,
            color_key="border_hairline",
            height_pt=0.75,
        )

    src_box = T.grid_box(1, 10, T.FOOTNOTE_TOP_IN, T.FOOTNOTE_H_IN)
    add_textbox(
        slide,
        src_box,
        source_text,
        font_key="sans",
        size_pt=12,
        color_key="ink_muted",
        line_spacing=1.15,
        valign=MSO_ANCHOR.MIDDLE,
    )

    cnt_box = T.grid_box(11, 12, T.FOOTNOTE_TOP_IN, T.FOOTNOTE_H_IN)
    add_textbox(
        slide,
        cnt_box,
        f"{slide_num:02d} / {total_slides:02d}",
        font_key="mono",
        size_pt=14,
        color_key="ink_muted",
        align=PP_ALIGN.RIGHT,
        line_spacing=1.15,
        valign=MSO_ANCHOR.MIDDLE,
    )


# ---------------------------------------------------------------------------
# Segmented Progress Bar Definition (5 Parts, Indonesian Academic Defense)
# ---------------------------------------------------------------------------
PROGRESS_SEGMENTS = [
    ("01 PENDAHULUAN", 2, 5),
    ("02 KAJIAN PUSTAKA", 6, 8),
    ("03 METODOLOGI", 9, 12),
    ("04 EKSPERIMEN", 13, 17),
    ("05 PENUTUP", 18, 20),
]


def add_rich_paragraph(
    paragraph,
    segments: list[tuple],
    *,
    default_font_key: str = "sans",
    default_size_pt: float = 18,
    default_color_key: str = "ink_secondary",
    line_spacing: float = 1.28,
    align: PP_ALIGN = PP_ALIGN.LEFT,
) -> None:
    """
    Append rich inline runs to a paragraph.
    Each segment tuple is (text, opts_dict) or plain (text,).
    Supported opts: bold, italic, mono, color_key, size_pt, sub, sup.
    """
    paragraph.alignment = align
    paragraph.line_spacing = line_spacing
    for seg in segments:
        if isinstance(seg, str):
            text, opts = seg, {}
        elif len(seg) == 1:
            text, opts = seg[0], {}
        else:
            text, opts = seg[0], seg[1]
        run = paragraph.add_run()
        run.text = text
        fkey = "mono" if opts.get("mono") else opts.get("font_key", default_font_key)
        run.font.name = T.FONTS[fkey]
        run.font.size = Pt(opts.get("size_pt", default_size_pt))
        run.font.bold = bool(opts.get("bold", False))
        run.font.italic = bool(opts.get("italic", False))
        run.font.color.rgb = T.COLORS[opts.get("color_key", default_color_key)]
        if opts.get("sub"):
            run._r.get_or_add_rPr().set("baseline", "-25000")
        elif opts.get("sup"):
            run._r.get_or_add_rPr().set("baseline", "30000")


def add_segmented_footer(
    slide: Slide,
    slide_num: int,
    total_slides: int = 20,
    *,
    source_text: str = "",
    segments: list[tuple[str, int, int]] | None = None,
) -> None:
    """
    Global tight segmented progress bar at the bottom of slides 02..20.
    - Thin 1.5 pt segmented rail spanning cols 1..10 (active=Deep Pine, done=Border Strong, upcoming=Hairline)
    - Tiny whisper-quiet segment labels directly below the rail (active bold 10pt, inactive dimmed 8.5pt)
    - Far-right slide counter (e.g., 04 / 20)
    - Optional compact source footnote directly above the rail
    """
    segs = segments or PROGRESS_SEGMENTS

    # Optional compact footnote line just above the rail
    if source_text:
        add_textbox(
            slide,
            T.Box(T.MARGIN_LEFT_IN, 6.56, T.CONTENT_W_IN, 0.24),
            source_text,
            font_key="sans",
            size_pt=11.5,
            color_key="ink_muted",
            line_spacing=1.05,
            valign=MSO_ANCHOR.BOTTOM,
        )

    rail_left = T.MARGIN_LEFT_IN
    rail_total_w = 10.75
    rail_y = 6.90
    gap = 0.08
    n = len(segs)
    seg_w = (rail_total_w - (n - 1) * gap) / n

    for idx, (label, start_s, end_s) in enumerate(segs):
        sx = rail_left + idx * (seg_w + gap)
        is_active = start_s <= slide_num <= end_s
        is_done = slide_num > end_s

        if is_active:
            bar_color = "pine_primary"
            bar_h_pt = 2.0
            lbl_color = "pine_deep"
            lbl_size = 9.5
            lbl_bold = True
        elif is_done:
            bar_color = "border_strong"
            bar_h_pt = 1.4
            lbl_color = "ink_muted"
            lbl_size = 8.5
            lbl_bold = False
        else:
            bar_color = "border_hairline"
            bar_h_pt = 1.4
            lbl_color = "ink_dim"
            lbl_size = 8.5
            lbl_bold = False

        # Rail segment
        bar = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(sx),
            Inches(rail_y),
            Inches(seg_w),
            Pt(bar_h_pt),
        )
        bar.fill.solid()
        bar.fill.fore_color.rgb = T.COLORS[bar_color]
        bar.line.fill.background()
        _disable_shadow(bar)

        # Tiny segment label beneath rail
        tb = add_textbox(
            slide,
            T.Box(sx, rail_y + 0.07, seg_w, 0.22),
            label,
            font_key="mono",
            size_pt=lbl_size,
            bold=lbl_bold,
            color_key=lbl_color,
            align=PP_ALIGN.LEFT,
            valign=MSO_ANCHOR.TOP,
            line_spacing=1.0,
        )
        for r in tb.text_frame.paragraphs[0].runs:
            r._r.get_or_add_rPr().set("spc", "30")

    # Far-right slide counter aligned vertically with rail + label
    add_textbox(
        slide,
        T.Box(T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - 1.15, rail_y - 0.06, 1.15, 0.34),
        f"{slide_num:02d} / {total_slides:02d}",
        font_key="mono",
        size_pt=12.5,
        bold=False,
        color_key="ink_muted",
        align=PP_ALIGN.RIGHT,
        valign=MSO_ANCHOR.MIDDLE,
        line_spacing=1.0,
    )


def set_cell_borders(
    cell,
    *,
    top: tuple[str, float] | None = None,
    bottom: tuple[str, float] | None = None,
    left: tuple[str, float] | None = None,
    right: tuple[str, float] | None = None,
) -> None:
    """
    Set crisp per-side XML borders on a python-pptx table cell.
    Each side is (hex_color, width_pt) or None for no border.
    Strictly preserves OpenXML CT_TableCellProperties child order:
    lnL, lnR, lnT, lnB MUST appear before solidFill/noFill.
    """
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("lnL", "lnR", "lnT", "lnB"):
        existing = tcPr.find(qn(f"a:{tag}"))
        if existing is not None:
            tcPr.remove(existing)

    # Insert in reverse schema order at index 0 -> results in lnL, lnR, lnT, lnB
    ordered = [("lnB", bottom), ("lnT", top), ("lnR", right), ("lnL", left)]
    for tag, spec in ordered:
        ln = OxmlElement(f"a:{tag}")
        if spec is None:
            ln.set("w", "0")
            ln.append(OxmlElement("a:noFill"))
        else:
            hex_color, width_pt = spec
            ln.set("w", str(int(width_pt * 12700)))  # 1 pt = 12700 EMU
            ln.set("cap", "flat")
            ln.set("cmpd", "sng")
            ln.set("algn", "ctr")
            solid = OxmlElement("a:solidFill")
            srgb = OxmlElement("a:srgbClr")
            srgb.set("val", hex_color.lstrip("#").upper())
            solid.append(srgb)
            ln.append(solid)
        tcPr.insert(0, ln)
