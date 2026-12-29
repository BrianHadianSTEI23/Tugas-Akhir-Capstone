"""
t20_s07_gap_matrix.py — Slide 07: Matriks Kesenjangan Literatur (Tabel II.1).
Heat-shading lembut menyorot celah riset dan baris metode usulan berwarna Deep Pine tint.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

import theme as T
from components import (
    add_header,
    add_segmented_footer,
    add_textbox,
    set_cell_borders,
    set_slide_bg,
)


HEADERS = [
    "Pendekatan / Literatur",
    "Tanpa Peta\n(Map-Free)",
    "Hierarki\nL > 1",
    "Residual\nReuse",
    "Edge Real-Time\n(8 GB)",
]

ROWS = [
    ("Nav2 (Macenski dkk., 2020)",    "✗", "✗", "✗", "✓"),
    ("DWA / IBVS Klasik",             "✓", "✗", "✗", "✓"),
    ("GC-ACT / VLA (SmolVLA)",        "✓", "✗", "✗", "△"),
    ("Flat LeWM + IDM",               "✓", "✗", "✗", "△"),
    ("H-JEPA Asli (L = 3)",           "✓", "✓", "✗", "✗"),
    ("H-JEPA + Reuse (Usulan TA)",    "✓", "✓", "✓", "✓"),
]


def _clear_table_style(table) -> None:
    tblPr = table._tbl.tblPr
    for attr in ("firstRow", "lastRow", "firstCol", "lastCol", "bandRow", "bandCol"):
        tblPr.set(attr, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        tblPr.remove(sid)


def build(prs, *, slide_num: int = 7, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="02 · Matriks Kesenjangan Literatur (Tabel II.1)",
        title="Belum ada metode yang menyatukan hierarki, reuse, dan eksekusi edge",
        title_size_pt=24.5,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    col_w = [4.20, 1.95, 1.85, 1.90, 2.10]
    row_h = [0.70, 0.60, 0.60, 0.60, 0.60, 0.60, 0.68]
    tbl_shape = slide.shapes.add_table(7, 5, Inches(T.MARGIN_LEFT_IN), Inches(1.66), Inches(T.CONTENT_W_IN), Inches(sum(row_h)))
    tbl = tbl_shape.table
    _clear_table_style(tbl)

    for ci, cw in enumerate(col_w): tbl.columns[ci].width = Inches(cw)
    for ri, rh in enumerate(row_h): tbl.rows[ri].height = Inches(rh)

    for ci, htext in enumerate(HEADERS):
        cell = tbl.cell(0, ci)
        cell.fill.solid(); cell.fill.fore_color.rgb = T.COLORS["ivory_card"]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.18); cell.margin_right = Inches(0.12)
        set_cell_borders(cell, top=(T.HEX["border_strong"], 1.2), bottom=(T.HEX["border_strong"], 1.2))
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
        p.line_spacing = 1.12
        r = p.add_run(); r.text = htext
        r.font.name = T.FONTS["sans"]; r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = T.COLORS["ink_primary"]

    for idx, rvals in enumerate(ROWS):
        is_prop = idx == len(ROWS) - 1
        ri = idx + 1
        for ci, val in enumerate(rvals):
            cell = tbl.cell(ri, ci)
            if is_prop:
                fill_key = "pine_tint_12"
            elif ci in (3, 4) and val == "✗":
                fill_key = "crimson_tint_12"   # subtle heat-shading highlighting the empty gap
            else:
                fill_key = "ivory_canvas"
            cell.fill.solid(); cell.fill.fore_color.rgb = T.COLORS[fill_key]
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.18); cell.margin_right = Inches(0.12)
            set_cell_borders(
                cell,
                top=(T.HEX["pine_primary"], 1.1) if is_prop else None,
                bottom=(T.HEX["pine_primary"], 1.4) if is_prop else (T.HEX["border_hairline"], 0.85),
            )
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = p.add_run(); r.text = val
            if val == "✓":
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(18); r.font.bold = True
                r.font.color.rgb = T.COLORS["pine_deep"] if is_prop else T.COLORS["pine_primary"]
            elif val == "✗":
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(16.5)
                r.font.color.rgb = T.COLORS["crimson_accent"] if ci in (3, 4) else T.COLORS["ink_dim"]
            elif val == "△":
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(16); r.font.bold = True
                r.font.color.rgb = T.COLORS["ochre_accent"]
            else:
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(15.5)
                r.font.bold = is_prop
                r.font.color.rgb = T.COLORS["ink_primary"] if is_prop else T.COLORS["ink_secondary"]

    add_textbox(
        slide,
        T.grid_box(1, 12, 6.16, 0.28),
        "✓  Didukung penuh     △  Parsial / terbatas     ✗  Belum didukung     Area merah muda menyorot celah utama literatur.",
        font_key="sans",
        size_pt=12.5,
        color_key="ink_muted",
    )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Ringkasan Tabel II.1 Proposal Tugas Akhir (13523093).",
    )
    return slide
