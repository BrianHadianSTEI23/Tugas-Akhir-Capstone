"""
t20_s09_formulation.py — Slide 09: Formulasi Masalah Formal.
Blok persamaan terpusat (Lampiran A.1–A.2) + tabel definisi simbol bersih.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

import theme as T
from components import (
    add_hairline_card,
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_cell_borders,
    set_slide_bg,
)


SYMBOLS = [
    ("oₜ, o_g", "Citra kamera depan (FPV) saat ini dan citra tujuan zero-shot (128 × 128 RGB)."),
    ("zₜ⁽ˡ⁾", "Representasi laten tingkat hierarki l ∈ {1, 2, 3} hasil encoder ViT-Tiny/16."),
    ("aₜ = (vₓ, ω_z)", "Aksi kendali 2-DOF unicycle: kecepatan translasi dan laju rotasi."),
    ("rₜ", "Sinyal residual satu langkah antara keadaan aktual dan prediksi nominal."),
    ("H, stride", "Horizon prediksi perencanaan ulang dan selang waktu antartingkat hierarki."),
]


def _clear_table_style(table) -> None:
    tblPr = table._tbl.tblPr
    for attr in ("firstRow", "lastRow", "firstCol", "lastCol", "bandRow", "bandCol"):
        tblPr.set(attr, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        tblPr.remove(sid)


def build(prs, *, slide_num: int = 9, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="03 · Formulasi Masalah Formal",
        title="Optimasi NMPC di ruang laten meminimalkan jarak menuju tujuan",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Centered clean equation card
    ebox = T.grid_box(1, 12, 1.58, 1.24)
    add_hairline_card(slide, ebox, fill_key="ivory_card", border_key="border_strong", border_pt=1.0, rounded=True, corner_radius=0.04)

    add_textbox(slide, T.Box(ebox.left + 0.28, ebox.top + 0.14, 6.2, 0.24), "OBJEKTIF PERENCANAAN (LAMPIRAN A.2)", font_key="mono", size_pt=11.5, color_key="pine_deep")

    etb = slide.shapes.add_textbox(Inches(ebox.left + 0.4), Inches(ebox.top + 0.40), Inches(ebox.width - 0.8), Inches(0.68))
    etf = etb.text_frame; etf.word_wrap = False; etf.vertical_anchor = MSO_ANCHOR.MIDDLE
    add_rich_paragraph(
        etf.paragraphs[0],
        [
            ("a", {"font_key": "serif", "italic": True, "size_pt": 23}),
            ("*", {"font_key": "serif", "sup": True, "size_pt": 15}),
            ("t:t+H−1", {"font_key": "serif", "sub": True, "size_pt": 13, "italic": True}),
            ("  =  arg min  Σ ", {"font_key": "serif", "size_pt": 22}),
            ("‖ z", {"font_key": "serif", "italic": True, "size_pt": 23}),
            ("k", {"font_key": "serif", "sub": True, "italic": True, "size_pt": 14}),
            ("⁽ˡ⁾ − z", {"font_key": "serif", "size_pt": 22}),
            ("g", {"font_key": "serif", "sub": True, "italic": True, "size_pt": 14}),
            ("⁽ˡ⁾ ‖₂²   +   λ ", {"font_key": "serif", "size_pt": 22}),
            ("‖ Δa", {"font_key": "serif", "italic": True, "size_pt": 23}),
            ("k", {"font_key": "serif", "sub": True, "italic": True, "size_pt": 14}),
            (" ‖₂²", {"font_key": "serif", "size_pt": 22}),
            ("    dengan   z", {"font_key": "serif", "size_pt": 19, "color_key": "ink_muted"}),
            ("k+1", {"font_key": "serif", "sub": True, "size_pt": 13, "color_key": "ink_muted"}),
            (" = f", {"font_key": "serif", "size_pt": 19, "color_key": "ink_muted"}),
            ("θ", {"font_key": "serif", "sub": True, "italic": True, "size_pt": 13, "color_key": "ink_muted"}),
            ("(z", {"font_key": "serif", "size_pt": 19, "color_key": "ink_muted"}),
            ("k", {"font_key": "serif", "sub": True, "italic": True, "size_pt": 13, "color_key": "ink_muted"}),
            (", a", {"font_key": "serif", "size_pt": 19, "color_key": "ink_muted"}),
            ("k", {"font_key": "serif", "sub": True, "italic": True, "size_pt": 13, "color_key": "ink_muted"}),
            (") + g(r", {"font_key": "serif", "size_pt": 19, "color_key": "ink_muted"}),
            ("t", {"font_key": "serif", "sub": True, "italic": True, "size_pt": 13, "color_key": "ink_muted"}),
            (")", {"font_key": "serif", "size_pt": 19, "color_key": "ink_muted"}),
        ],
        align=PP_ALIGN.CENTER,
        line_spacing=1.1,
    )

    # Symbol definition table
    add_textbox(slide, T.grid_box(1, 6, 3.04, 0.24), "DEFINISI SIMBOL UTAMA", font_key="mono", size_pt=12.5, bold=True, color_key="ink_muted")

    row_h = [0.48, 0.50, 0.50, 0.50, 0.50, 0.50]
    tshape = slide.shapes.add_table(6, 2, Inches(T.MARGIN_LEFT_IN), Inches(3.32), Inches(T.CONTENT_W_IN), Inches(sum(row_h)))
    tbl = tshape.table
    _clear_table_style(tbl)
    tbl.columns[0].width = Inches(2.90)
    tbl.columns[1].width = Inches(9.10)
    for ri, rh in enumerate(row_h): tbl.rows[ri].height = Inches(rh)

    for ci, h in enumerate(["Simbol", "Pengertian Kontekstual"]):
        c = tbl.cell(0, ci)
        c.fill.solid(); c.fill.fore_color.rgb = T.COLORS["ivory_card"]
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_left = Inches(0.18)
        set_cell_borders(c, top=(T.HEX["border_strong"], 1.1), bottom=(T.HEX["border_strong"], 1.1))
        p = c.text_frame.paragraphs[0]
        r = p.add_run(); r.text = h
        r.font.name = T.FONTS["sans"]; r.font.size = Pt(14); r.font.bold = True; r.font.color.rgb = T.COLORS["ink_primary"]

    for idx, (sym, desc) in enumerate(SYMBOLS):
        ri = idx + 1
        for ci, val in enumerate([sym, desc]):
            c = tbl.cell(ri, ci)
            c.fill.solid(); c.fill.fore_color.rgb = T.COLORS["ivory_canvas"]
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.margin_left = Inches(0.18)
            set_cell_borders(c, bottom=(T.HEX["border_hairline"], 0.85))
            p = c.text_frame.paragraphs[0]
            if ci == 0:
                if sym == "oₜ, o_g":
                    add_rich_paragraph(p, [("o", {"italic": True}), ("t", {"sub": True, "italic": True}), (", o", {"italic": True}), ("g", {"sub": True, "italic": True})], default_font_key="serif", default_size_pt=16.5, default_color_key="pine_deep")
                elif sym == "aₜ = (vₓ, ω_z)":
                    add_rich_paragraph(p, [("a", {"italic": True}), ("t", {"sub": True, "italic": True}), (" = (v", {}), ("x", {"sub": True, "italic": True}), (", ω", {}), ("z", {"sub": True, "italic": True}), (")", {})], default_font_key="serif", default_size_pt=16, default_color_key="pine_deep")
                elif sym == "zₜ⁽ˡ⁾":
                    add_rich_paragraph(p, [("z", {"italic": True}), ("t", {"sub": True, "italic": True}), ("⁽ˡ⁾", {})], default_font_key="serif", default_size_pt=16.5, default_color_key="pine_deep")
                elif sym == "rₜ":
                    add_rich_paragraph(p, [("r", {"italic": True}), ("t", {"sub": True, "italic": True})], default_font_key="serif", default_size_pt=16.5, default_color_key="pine_deep")
                else:
                    r = p.add_run(); r.text = val; r.font.name = T.FONTS["serif"]; r.font.italic = True; r.font.size = Pt(15.5); r.font.color.rgb = T.COLORS["pine_deep"]
            else:
                r = p.add_run(); r.text = val; r.font.name = T.FONTS["sans"]; r.font.size = Pt(15); r.font.color.rgb = T.COLORS["ink_secondary"]

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Lampiran A.1–A.2 dan Daftar Simbol Proposal Tugas Akhir (13523093).",
    )
    return slide
