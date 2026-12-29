"""
slide_04_matrix.py — Literature / Method Comparison Matrix.
Clean hairline 5 rows × 5 columns table with subtle clay tint on the bottom
'Proposed Method' row and crisp monochrome check/cross markers.
"""

from __future__ import annotations

from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

import theme as T
from components import add_footer, add_header, add_textbox, set_cell_borders, set_slide_bg


HEADERS = [
    "Method",
    "Episodic\nMemory",
    "Latent State\nCompression",
    "Occlusion\nRobustness",
    "Control\nFrequency",
]

ROWS = [
    ("RT-2 (Brohan et al., 2023)",         "✗", "✗", "Low",       "3 Hz"),
    ("Octo (Ghosh et al., 2024)",          "✗", "✓", "Moderate",  "5 Hz"),
    ("OpenVLA (Kim et al., 2024)",         "✗", "✗", "Moderate",  "5 Hz"),
    ("MemVLA-Base (Ablation)",             "✓", "✗", "High",      "8 Hz"),
    ("Memory-VLA + Belief (Ours)",         "✓", "✓", "Very High", "10 Hz"),
]


def _clear_table_style(table) -> None:
    """Strip PowerPoint's default tableStyleId so explicit cell fills/borders render crisply."""
    tblPr = table._tbl.tblPr
    for attr in ("firstRow", "lastRow", "firstCol", "lastCol", "bandRow", "bandCol"):
        tblPr.set(attr, "0")
    style_id = tblPr.find(qn("a:tableStyleId"))
    if style_id is not None:
        tblPr.remove(style_id)


def build(prs, *, slide_num: int = 4, total_slides: int = 4):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="04 · Related Work Matrix",
        title="Existing VLA policies lack explicit memory at real-time control rates",
        title_size_pt=26,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    # Table geometry: full 12 columns, stops well above legend & footer rule
    n_rows = 1 + len(ROWS)
    n_cols = len(HEADERS)
    tbl_left = T.MARGIN_LEFT_IN
    tbl_top = 1.72
    tbl_w = T.CONTENT_W_IN
    row_heights = [0.72, 0.70, 0.70, 0.70, 0.70, 0.78]
    tbl_h = sum(row_heights)  # 4.30" -> bottom at 6.02"

    shape = slide.shapes.add_table(
        n_rows, n_cols,
        Inches(tbl_left), Inches(tbl_top),
        Inches(tbl_w), Inches(tbl_h),
    )
    table = shape.table
    _clear_table_style(table)

    col_widths = [4.08, 1.92, 2.08, 2.08, 1.84]
    for ci, cw in enumerate(col_widths):
        table.columns[ci].width = Inches(cw)
    for ri, rh in enumerate(row_heights):
        table.rows[ri].height = Inches(rh)

    # --- Header Row ---
    for ci, htext in enumerate(HEADERS):
        cell = table.cell(0, ci)
        cell.fill.solid()
        cell.fill.fore_color.rgb = T.COLORS["ivory_card"]
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.18)
        cell.margin_right = Inches(0.14)
        cell.margin_top = Inches(0.08)
        cell.margin_bottom = Inches(0.08)

        set_cell_borders(
            cell,
            top=(T.HEX["border_strong"], 1.2),
            bottom=(T.HEX["border_strong"], 1.2),
            left=None,
            right=None,
        )

        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
        p.line_spacing = 1.15
        run = p.add_run()
        run.text = htext
        run.font.name = T.FONTS["sans"]
        run.font.size = Pt(14.5)
        run.font.bold = True
        run.font.color.rgb = T.COLORS["ink_primary"]

    # --- Data Rows ---
    for r_idx, row_vals in enumerate(ROWS):
        is_proposed = r_idx == len(ROWS) - 1
        ri = r_idx + 1
        bg_color = T.COLORS["pine_tint_12"] if is_proposed else T.COLORS["ivory_canvas"]
        bottom_border = (
            (T.HEX["pine_primary"], 1.4)
            if is_proposed
            else (T.HEX["border_hairline"], 0.9)
        )
        top_border = (T.HEX["pine_primary"], 1.1) if is_proposed else None

        for ci, val in enumerate(row_vals):
            cell = table.cell(ri, ci)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_color
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.18)
            cell.margin_right = Inches(0.14)
            cell.margin_top = Inches(0.06)
            cell.margin_bottom = Inches(0.06)

            set_cell_borders(
                cell,
                top=top_border,
                bottom=bottom_border,
                left=None,
                right=None,
            )

            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            run = p.add_run()
            run.text = val

            if val == "✓":
                run.font.name = T.FONTS["sans"]
                run.font.size = Pt(19)
                run.font.bold = True
                run.font.color.rgb = T.COLORS["pine_primary"] if not is_proposed else T.COLORS["pine_deep"]
            elif val == "✗":
                run.font.name = T.FONTS["sans"]
                run.font.size = Pt(17)
                run.font.bold = False
                run.font.color.rgb = T.COLORS["ink_dim"]
            elif ci == 4:
                run.font.name = T.FONTS["mono"]
                run.font.size = Pt(16)
                run.font.bold = is_proposed
                run.font.color.rgb = T.COLORS["ink_primary"] if is_proposed else T.COLORS["ink_secondary"]
            else:
                run.font.name = T.FONTS["sans"]
                run.font.size = Pt(16) if ci == 0 else Pt(15.5)
                run.font.bold = is_proposed
                run.font.color.rgb = T.COLORS["ink_primary"] if is_proposed else T.COLORS["ink_secondary"]

    # Crisp legend note cleanly positioned between table bottom (6.02") and footer rule (6.74")
    add_textbox(
        slide,
        T.grid_box(1, 12, 6.24, 0.30),
        "✓  Supported natively     ✗  Not supported     Highlighted row indicates the proposed capstone architecture.",
        font_key="sans",
        size_pt=13,
        color_key="ink_muted",
    )

    add_footer(
        slide,
        "Comparison synthesized from published VLA papers and internal ablation specs (control rate measured on RTX 4090).",
        slide_num,
        total_slides,
    )
    return slide
