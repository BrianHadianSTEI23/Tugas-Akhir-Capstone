"""
t20_s16_ablation.py — Slide 16: Tabel Studi Ablasi (Gaya Tabel C.1–C.3).
Angka terbaik dicetak tebal; baris 'H-JEPA Penuh' diberi tint Deep Pine.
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
    "Varian / Konfigurasi",
    "SR (%)\n↑",
    "SPL\n↑",
    "Latensi\n(ms) ↓",
    "VRAM\n(GB) ↓",
    "Kemonotonan\n(−ρₛ) ↑",
]

# (name, sr, spl, lat, vram, mono, is_best_tuple, is_full)
ROWS = [
    ("Datar (L = 1, tanpa IDM)",         "36,0", "0,29", "42",  "1,8", "0,41", (False, False, True,  True,  False), False),
    ("H-JEPA L = 2 (tanpa SIGReg)",      "54,0", "0,44", "68",  "2,4", "0,58", (False, False, False, False, False), False),
    ("H-JEPA L = 3 (tanpa IDM)",         "66,0", "0,55", "96",  "3,1", "0,66", (False, False, False, False, False), False),
    ("H-JEPA L = 3 (+IDM, cold-start)",  "74,0", "0,62", "184", "3,4", "0,73", (False, False, False, False, False), False),
    ("H-JEPA L = 3 (+IDM, warm+reuse)",  "76,0", "0,65", "78",  "3,2", "0,75", (True,  True,  False, False, True),  True),
]


def _clear_table_style(table) -> None:
    tblPr = table._tbl.tblPr
    for attr in ("firstRow", "lastRow", "firstCol", "lastCol", "bandRow", "bandCol"):
        tblPr.set(attr, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        tblPr.remove(sid)


def build(prs, *, slide_num: int = 16, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="04 · Tabel Studi Ablasi",
        title="IDM dan warm-start menjaga akurasi tinggi sambil memangkas latensi",
        title_size_pt=24.5,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    col_w = [4.10, 1.48, 1.38, 1.56, 1.50, 1.98]
    row_h = [0.74, 0.68, 0.68, 0.68, 0.68, 0.76]
    tshape = slide.shapes.add_table(6, 6, Inches(T.MARGIN_LEFT_IN), Inches(1.70), Inches(T.CONTENT_W_IN), Inches(sum(row_h)))
    tbl = tshape.table
    _clear_table_style(tbl)
    for ci, cw in enumerate(col_w): tbl.columns[ci].width = Inches(cw)
    for ri, rh in enumerate(row_h): tbl.rows[ri].height = Inches(rh)

    for ci, htext in enumerate(HEADERS):
        cell = tbl.cell(0, ci)
        cell.fill.solid(); cell.fill.fore_color.rgb = T.COLORS["ivory_card"]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.16); cell.margin_right = Inches(0.12)
        set_cell_borders(cell, top=(T.HEX["border_strong"], 1.2), bottom=(T.HEX["border_strong"], 1.2))
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
        p.line_spacing = 1.12
        r = p.add_run(); r.text = htext
        r.font.name = T.FONTS["sans"]; r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = T.COLORS["ink_primary"]

    for r_idx, (name, sr, spl, lat, vram, mono, bests, is_full) in enumerate(ROWS):
        ri = r_idx + 1
        vals = [name, sr, spl, lat, vram, mono]
        for ci, val in enumerate(vals):
            cell = tbl.cell(ri, ci)
            cell.fill.solid(); cell.fill.fore_color.rgb = T.COLORS["pine_tint_12" if is_full else "ivory_canvas"]
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.16); cell.margin_right = Inches(0.12)
            set_cell_borders(
                cell,
                top=(T.HEX["pine_primary"], 1.1) if is_full else None,
                bottom=(T.HEX["pine_primary"], 1.4) if is_full else (T.HEX["border_hairline"], 0.85),
            )
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = p.add_run(); r.text = val
            if ci == 0:
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(15); r.font.bold = is_full
                r.font.color.rgb = T.COLORS["ink_primary"] if is_full else T.COLORS["ink_secondary"]
            else:
                is_best = bests[ci - 1]
                r.font.name = T.FONTS["mono"]; r.font.size = Pt(15)
                r.font.bold = is_best or is_full
                r.font.color.rgb = T.COLORS["pine_deep"] if (is_best and is_full) else (T.COLORS["ink_primary"] if is_best else T.COLORS["ink_secondary"])

    add_textbox(
        slide,
        T.grid_box(1, 12, 6.08, 0.30),
        "Angka tebal menandakan capaian terbaik per metrik.  Baris hijau menunjukkan konfigurasi usulan lengkap.",
        font_key="sans",
        size_pt=12.5,
        color_key="ink_muted",
    )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Catatan: Format tabel terkalibrasi mengikuti Tabel C.1–C.3 (nilai contoh target; perbarui dari log final E1–E6).",
    )
    return slide
