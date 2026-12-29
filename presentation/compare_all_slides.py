"""
compare_all_slides.py — Generates all 4 calibration slides across all 4 candidate palettes.
Also applies the two layout fixes flagged by the user:
  - Slide 2: Proper subscripts (qₜ, âₜ:ₜ₊₁₅, zₜ) using SVG <tspan> and PowerPoint XML baseline="-25000".
  - Slide 3: Clean placement of proposed bar labels inside the solid bar top (zero collision with 82% dashed line).

Outputs:
  output/palette_decks/<id>_<slug>.pptx
  output/palette_decks/assets/<id>_arch.svg / .png
  output/palette_decks/assets/<id>_chart.png
"""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

import theme as T
from assets.render_architecture_svg import render_svg_to_png
from plot_style import apply_style, style_axes, add_reference_line


ROOT = Path(__file__).resolve().parent
OUT_ROOT = ROOT / "output" / "palette_decks"
ASSET_ROOT = OUT_ROOT / "assets"

PALETTES = [
    {
        "id": "01",
        "slug": "deep_pine",
        "name": "Deep Pine & Warm Ochre",
        "tag": "WARM EDITORIAL",
        "canvas": "#FAF9F5",
        "card": "#F5F4ED",
        "mat": "#E8E6DC",
        "white": "#FFFFFF",
        "ink_primary": "#141413",
        "ink_secondary": "#30302E",
        "ink_muted": "#5E5D59",
        "ink_dim": "#87867F",
        "border": "#DEDCD1",
        "border_strong": "#C2C0B6",
        "chart_stroke": "#3D3D3A",
        "cloud_light": "#D1CFC5",
        "accent": "#2B6E5C",
        "accent_deep": "#1E5244",
        "accent_tint": "#E1E8E3",
        "secondary": "#C7823B",
        "secondary_tint": "#F4EBDF",
        "positive": "#2B6E5C",
        "error": "#B84A42",
    },
    {
        "id": "02",
        "slug": "mineral_cobalt",
        "name": "Mineral Cobalt & Warm Amber",
        "tag": "CRISP ROBOTICS & SYSTEMS",
        "canvas": "#F7F8FA",
        "card": "#F0F2F5",
        "mat": "#E3E6EC",
        "white": "#FFFFFF",
        "ink_primary": "#15181E",
        "ink_secondary": "#2E333D",
        "ink_muted": "#5A606B",
        "ink_dim": "#858B96",
        "border": "#D6DAE2",
        "border_strong": "#B8BFC9",
        "chart_stroke": "#383E4A",
        "cloud_light": "#CFD4DC",
        "accent": "#2563A6",
        "accent_deep": "#1B4B80",
        "accent_tint": "#DEE6F0",
        "secondary": "#C27D38",
        "secondary_tint": "#F1E9E3",
        "positive": "#4B7F62",
        "error": "#B84242",
    },
    {
        "id": "03",
        "slug": "swiss_indigo",
        "name": "Swiss Indigo & Mineral Teal",
        "tag": "MODERN ML LAB",
        "canvas": "#F9F9FB",
        "card": "#F2F3F7",
        "mat": "#E6E8EF",
        "white": "#FFFFFF",
        "ink_primary": "#161822",
        "ink_secondary": "#2D3142",
        "ink_muted": "#5B5F70",
        "ink_dim": "#868A9B",
        "border": "#D8DBE5",
        "border_strong": "#BABFD0",
        "chart_stroke": "#373B4E",
        "cloud_light": "#D0D4E0",
        "accent": "#4353B2",
        "accent_deep": "#323F8F",
        "accent_tint": "#E3E5F2",
        "secondary": "#2E807D",
        "secondary_tint": "#E1EAEC",
        "positive": "#2E807D",
        "error": "#C04851",
    },
    {
        "id": "04",
        "slug": "warm_parchment",
        "name": "Warm Parchment & Oxblood",
        "tag": "HIGH-CONTRAST ACADEMIC",
        "canvas": "#FAF8F5",
        "card": "#F4F1EC",
        "mat": "#E7E3DB",
        "white": "#FFFFFF",
        "ink_primary": "#171514",
        "ink_secondary": "#332F2C",
        "ink_muted": "#615C56",
        "ink_dim": "#8A847D",
        "border": "#DDD7CE",
        "border_strong": "#C0B9AE",
        "chart_stroke": "#3F3A36",
        "cloud_light": "#D2CCC2",
        "accent": "#9E3B3B",
        "accent_deep": "#7D2A2A",
        "accent_tint": "#EFE1DF",
        "secondary": "#466D8A",
        "secondary_tint": "#E4E7E8",
        "positive": "#647D52",
        "error": "#9E3B3B",
    },
]


def rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def no_shadow(shape) -> None:
    shape.shadow.inherit = False
    spPr = shape._element.find(qn("p:spPr"))
    if spPr is None:
        return
    eff = spPr.find(qn("a:effectLst"))
    if eff is not None:
        spPr.remove(eff)
    spPr.append(OxmlElement("a:effectLst"))


def set_bg(slide, hex_color: str) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(hex_color)


def add_rect(slide, left: float, top: float, w: float, h: float, fill_hex: str | None, line_hex: str | None = None, line_pt: float = 0.9, rounded: bool = False, radius: float = 0.025):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(st, Inches(left), Inches(top), Inches(w), Inches(h))
    if rounded and len(s.adjustments) > 0:
        s.adjustments[0] = radius
    if fill_hex:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill_hex)
    else:
        s.fill.background()
    if line_hex:
        s.line.color.rgb = rgb(line_hex)
        s.line.width = Pt(line_pt)
    else:
        s.line.fill.background()
    no_shadow(s)
    return s


def add_oval(slide, left: float, top: float, w: float, h: float, fill_hex: str | None, line_hex: str | None = None, line_pt: float = 1.0):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(left), Inches(top), Inches(w), Inches(h))
    if fill_hex:
        s.fill.solid()
        s.fill.fore_color.rgb = rgb(fill_hex)
    else:
        s.fill.background()
    if line_hex:
        s.line.color.rgb = rgb(line_hex)
        s.line.width = Pt(line_pt)
    else:
        s.line.fill.background()
    no_shadow(s)
    return s


def add_text(slide, left: float, top: float, w: float, h: float, text: str, *, font: str, size_pt: float, color_hex: str, bold: bool = False, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing: float = 1.2, spc: str | None = None):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size_pt)
    r.font.bold = bold
    r.font.color.rgb = rgb(color_hex)
    if spc:
        r._r.get_or_add_rPr().set("spc", spc)
    return tb


def add_header(slide, pal: dict, kicker: str, title: str, title_size_pt: float = 26) -> None:
    add_text(slide, T.MARGIN_LEFT_IN, T.HEADER_TOP_IN, 10.0, T.KICKER_H_IN, kicker.upper(),
             font=T.FONTS["mono"], size_pt=14, color_hex=pal["ink_muted"], line_spacing=1.1, spc="60")
    add_text(slide, T.MARGIN_LEFT_IN, T.TITLE_TOP_IN, T.CONTENT_W_IN, 0.52, title,
             font=T.FONTS["sans"], size_pt=title_size_pt, bold=True, color_hex=pal["ink_primary"], line_spacing=1.14)
    add_rect(slide, T.MARGIN_LEFT_IN, 1.32, T.CONTENT_W_IN, 0.012, pal["border"], None)


def add_footer(slide, pal: dict, source: str, slide_num: int, total: int = 4) -> None:
    add_rect(slide, T.MARGIN_LEFT_IN, T.FOOTNOTE_TOP_IN - 0.11, T.CONTENT_W_IN, 0.010, pal["border"], None)
    add_text(slide, T.MARGIN_LEFT_IN, T.FOOTNOTE_TOP_IN, 9.97, T.FOOTNOTE_H_IN, source,
             font=T.FONTS["sans"], size_pt=12, color_hex=pal["ink_muted"], valign=MSO_ANCHOR.MIDDLE, line_spacing=1.15)
    add_text(slide, T.col_x(11), T.FOOTNOTE_TOP_IN, T.col_span_w(11, 12), T.FOOTNOTE_H_IN, f"{slide_num:02d} / {total:02d}",
             font=T.FONTS["mono"], size_pt=14, color_hex=pal["ink_muted"], align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)


def set_cell_borders(cell, *, top=None, bottom=None, left=None, right=None) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("lnL", "lnR", "lnT", "lnB"):
        existing = tcPr.find(qn(f"a:{tag}"))
        if existing is not None:
            tcPr.remove(existing)
    for tag, spec in [("lnB", bottom), ("lnT", top), ("lnR", right), ("lnL", left)]:
        ln = OxmlElement(f"a:{tag}")
        if spec is None:
            ln.set("w", "0")
            ln.append(OxmlElement("a:noFill"))
        else:
            hex_color, width_pt = spec
            ln.set("w", str(int(width_pt * 12700)))
            ln.set("cap", "flat")
            ln.set("cmpd", "sng")
            ln.set("algn", "ctr")
            solid = OxmlElement("a:solidFill")
            srgb = OxmlElement("a:srgbClr")
            srgb.set("val", hex_color.lstrip("#").upper())
            solid.append(srgb)
            ln.append(solid)
        tcPr.insert(0, ln)


def clear_table_style(table) -> None:
    tblPr = table._tbl.tblPr
    for attr in ("firstRow", "lastRow", "firstCol", "lastCol", "bandRow", "bandCol"):
        tblPr.set(attr, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        tblPr.remove(sid)


def generate_themed_svg(pal: dict) -> Path:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 450" width="2400" height="900">
  <defs>
    <marker id="arrow-neutral" viewBox="0 0 10 10" refX="8.5" refY="5"
            markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="{pal['ink_dim']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="arrow-accent" viewBox="0 0 10 10" refX="8.5" refY="5"
            markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="{pal['accent_deep']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <style>
      .sans-title {{ font-family: Arial, Helvetica, sans-serif; font-weight: 700; fill: {pal['ink_primary']}; }}
      .sans-sub   {{ font-family: Arial, Helvetica, sans-serif; font-weight: 400; fill: {pal['ink_muted']}; }}
      .sans-acc   {{ font-family: Arial, Helvetica, sans-serif; font-weight: 700; fill: {pal['accent_deep']}; }}
      .mono-label {{ font-family: Consolas, 'Courier New', monospace; font-weight: 400; fill: {pal['ink_muted']}; }}
      .serif-eq   {{ font-family: Georgia, serif; fill: {pal['ink_primary']}; }}
      .serif-it   {{ font-family: Georgia, serif; font-style: italic; fill: {pal['ink_primary']}; }}
    </style>
  </defs>

  <!-- Outer Mat -->
  <rect x="0" y="0" width="1200" height="450" rx="14" ry="14" fill="{pal['mat']}"/>
  <!-- Inner Canvas -->
  <rect x="20" y="20" width="1160" height="410" rx="10" ry="10" fill="{pal['canvas']}" stroke="{pal['border']}" stroke-width="1.2"/>

  <!-- STAGE 1: PERCEPTION -->
  <rect x="44" y="48" width="310" height="304" rx="12" ry="12" fill="{pal['card']}" stroke="{pal['border_strong']}" stroke-width="1.4"/>
  <text x="64" y="80" class="mono-label" font-size="16" letter-spacing="1.2">01 · PERCEPTION</text>
  <line x1="64" y1="92" x2="334" y2="92" stroke="{pal['border']}" stroke-width="1.0"/>

  <rect x="64" y="110" width="270" height="62" rx="8" ry="8" fill="{pal['white']}" stroke="{pal['border_strong']}" stroke-width="1.2"/>
  <text x="82" y="138" class="sans-title" font-size="18.5">RGB-D Frames</text>
  <text x="82" y="160" class="sans-sub" font-size="15">Wrist + overhead views</text>
  <g transform="translate(292, 128)" fill="none" stroke="{pal['ink_dim']}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
    <rect x="0" y="5" width="26" height="18" rx="3"/>
    <circle cx="13" cy="14" r="4.5"/>
    <path d="M 7 5 L 9.5 1.5 L 16.5 1.5 L 19 5"/>
  </g>

  <rect x="64" y="184" width="270" height="62" rx="8" ry="8" fill="{pal['white']}" stroke="{pal['border_strong']}" stroke-width="1.2"/>
  <text x="82" y="212" class="sans-title" font-size="18.5">State &amp; Prompt</text>
  <text x="82" y="234" class="sans-sub" font-size="15">Joint pose <tspan font-style="italic">q</tspan><tspan dy="3.5" font-size="11.5" font-style="italic">t</tspan><tspan dy="-3.5"> &amp; goal text</tspan></text>
  <g transform="translate(295, 202)" fill="none" stroke="{pal['ink_dim']}" stroke-width="1.5" stroke-linecap="round">
    <rect x="0" y="0" width="22" height="26" rx="2.5"/>
    <line x1="5" y1="8" x2="17" y2="8"/>
    <line x1="5" y1="13" x2="17" y2="13"/>
    <line x1="5" y1="18" x2="13" y2="18"/>
  </g>

  <rect x="64" y="270" width="270" height="62" rx="8" ry="8" fill="{pal['mat']}" stroke="{pal['ink_dim']}" stroke-width="1.3"/>
  <text x="199" y="298" text-anchor="middle" class="sans-title" font-size="19">Frozen VLM Encoder</text>
  <text x="199" y="320" text-anchor="middle" class="sans-sub" font-size="15">Multimodal token stream</text>
  <path d="M 199 246 L 199 266" fill="none" stroke="{pal['ink_dim']}" stroke-width="1.5" marker-end="url(#arrow-neutral)"/>

  <!-- STAGE 2: MEMORY & LATENT BELIEF (12% Accent Tint) -->
  <rect x="400" y="48" width="408" height="304" rx="12" ry="12" fill="{pal['accent_tint']}" stroke="{pal['accent']}" stroke-width="1.6"/>
  <text x="424" y="80" class="mono-label" font-size="16" letter-spacing="1.2" style="fill:{pal['accent_deep']};font-weight:700;">02 · MEMORY &amp; LATENT BELIEF</text>
  <line x1="424" y1="92" x2="784" y2="92" stroke="{pal['accent']}" stroke-opacity="0.35" stroke-width="1.0"/>

  <rect x="424" y="110" width="360" height="72" rx="8" ry="8" fill="{pal['white']}" stroke="{pal['accent']}" stroke-width="1.3"/>
  <text x="444" y="140" class="sans-title" font-size="19.5">Episodic Scene Memory</text>
  <text x="444" y="164" class="sans-sub" font-size="15.5">Object-relation scene graph</text>
  <g transform="translate(728, 128)" fill="none" stroke="{pal['accent_deep']}" stroke-width="1.5">
    <line x1="7" y1="7" x2="29" y2="7"/>
    <line x1="7" y1="7" x2="18" y2="27"/>
    <line x1="29" y1="7" x2="18" y2="27"/>
    <circle cx="7" cy="7" r="4" fill="{pal['accent_tint']}"/>
    <circle cx="29" cy="7" r="4" fill="{pal['accent_tint']}"/>
    <circle cx="18" cy="27" r="4" fill="{pal['accent']}"/>
  </g>

  <!-- DASHED Latent State Box -->
  <rect x="424" y="218" width="360" height="114" rx="10" ry="10" fill="{pal['white']}" stroke="{pal['accent_deep']}" stroke-width="1.7" stroke-dasharray="7,5"/>
  <text x="604" y="248" text-anchor="middle" class="sans-acc" font-size="18.5">Latent Task-State Bottleneck</text>
  <text x="604" y="282" text-anchor="middle" class="serif-it" font-size="23">z<tspan dy="5" font-size="16">t</tspan><tspan dy="-5" class="serif-eq"> = f</tspan><tspan dy="5" font-size="16" class="serif-it">θ</tspan><tspan dy="-5" class="serif-eq">( e</tspan><tspan dy="5" font-size="16" class="serif-it">t</tspan><tspan dy="-5" class="serif-eq">, M</tspan><tspan dy="5" font-size="16" class="serif-it">t−1</tspan><tspan dy="-5" class="serif-eq"> )</tspan></text>
  <text x="604" y="313" text-anchor="middle" class="sans-sub" font-size="15">Updated each control tick · 10 Hz</text>

  <path d="M 560 182 L 560 214" fill="none" stroke="{pal['accent_deep']}" stroke-width="1.5" marker-end="url(#arrow-accent)"/>
  <path d="M 648 218 L 648 186" fill="none" stroke="{pal['accent_deep']}" stroke-width="1.5" marker-end="url(#arrow-accent)"/>
  <text x="548" y="205" text-anchor="end" class="sans-sub" font-size="14" style="fill:{pal['accent_deep']};">read</text>
  <text x="660" y="205" text-anchor="start" class="sans-sub" font-size="14" style="fill:{pal['accent_deep']};">write</text>

  <!-- STAGE 3: ACTION HEAD -->
  <rect x="854" y="48" width="302" height="304" rx="12" ry="12" fill="{pal['card']}" stroke="{pal['border_strong']}" stroke-width="1.4"/>
  <text x="876" y="80" class="mono-label" font-size="16" letter-spacing="1.2">03 · ACTION HEAD</text>
  <line x1="876" y1="92" x2="1134" y2="92" stroke="{pal['border']}" stroke-width="1.0"/>

  <rect x="876" y="110" width="258" height="82" rx="8" ry="8" fill="{pal['white']}" stroke="{pal['border_strong']}" stroke-width="1.2"/>
  <text x="1005" y="143" text-anchor="middle" class="sans-title" font-size="19.5">Diffusion Policy</text>
  <text x="1005" y="167" text-anchor="middle" class="sans-sub" font-size="15.5">16-step action chunking</text>

  <rect x="876" y="232" width="258" height="100" rx="8" ry="8" fill="{pal['secondary_tint']}" stroke="{pal['secondary']}" stroke-width="1.4"/>
  <text x="1005" y="264" text-anchor="middle" class="sans-title" font-size="19">7-DoF Joint Targets</text>
  <text x="1005" y="289" text-anchor="middle" class="sans-sub" font-size="15.5">+ gripper width command</text>
  <text x="1005" y="314" text-anchor="middle" class="mono-label" font-size="15.5" style="fill:{pal['ink_secondary']};">â<tspan dy="3.5" font-size="11.5">t:t+15</tspan><tspan dy="-3.5"> → robot</tspan></text>

  <path d="M 1005 192 L 1005 228" fill="none" stroke="{pal['ink_dim']}" stroke-width="1.5" marker-end="url(#arrow-neutral)"/>

  <!-- Inter-stage orthogonal arrows -->
  <path d="M 334 301 L 420 301" fill="none" stroke="{pal['accent_deep']}" stroke-width="1.8" marker-end="url(#arrow-accent)"/>
  <path d="M 784 275 L 830 275 L 830 151 L 872 151" fill="none" stroke="{pal['accent_deep']}" stroke-width="1.8" stroke-linejoin="round" marker-end="url(#arrow-accent)"/>

  <!-- Bottom equation band -->
  <path d="M 1005 332 L 1005 392 L 199 392 L 199 336" fill="none" stroke="{pal['ink_dim']}" stroke-width="1.4" stroke-dasharray="5,4" stroke-linejoin="round" marker-end="url(#arrow-neutral)"/>
  <rect x="382" y="370" width="444" height="42" rx="8" ry="8" fill="{pal['canvas']}" stroke="{pal['border']}" stroke-width="1.1"/>
  <text x="604" y="398" text-anchor="middle" class="serif-eq" font-size="20">
    We minimize &#x2016;a<tspan dy="4" font-size="14">t</tspan><tspan dy="-4"> &#x2212; &#x00E2;</tspan><tspan dy="4" font-size="14">t</tspan><tspan dy="-4">&#x2016;</tspan><tspan dy="4" font-size="14">2</tspan><tspan dy="-4"> </tspan><tspan dy="-7" font-size="13">2</tspan><tspan dy="7"> + &#x03BB; · </tspan><tspan class="serif-it">L</tspan><tspan dy="4" font-size="14">mem</tspan>
  </text>
</svg>"""
    svg_path = ASSET_ROOT / f"{pal['id']}_{pal['slug']}_arch.svg"
    png_path = ASSET_ROOT / f"{pal['id']}_{pal['slug']}_arch.png"
    svg_path.write_text(svg, encoding="utf-8")
    render_svg_to_png(svg_path, png_path, width=2400, height=900)
    return png_path


def generate_themed_chart(pal: dict) -> Path:
    apply_style()
    categories = ["Drawer\nSearch", "Nested\nSorting", "Tool\nHandover", "Multi-Step\nAssembly"]
    base_vals, base_errs = [58, 41, 63, 46], [5.2, 6.4, 4.9, 6.1]
    prop_vals, prop_errs = [74, 63, 79, 64], [3.1, 3.4, 2.8, 3.2]

    fig, ax = plt.subplots(figsize=(7.6, 4.45), dpi=300)
    fig.patch.set_facecolor(pal["canvas"])
    ax.set_facecolor(pal["canvas"])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(pal["border_strong"])
    ax.spines["bottom"].set_linewidth(0.9)
    ax.grid(True, axis="y", color=pal["border"], linewidth=0.8, zorder=0)
    ax.xaxis.grid(False)
    ax.set_axisbelow(True)

    x = np.arange(len(categories))
    width = 0.34
    err_kw = dict(ecolor=pal["chart_stroke"], elinewidth=1.0, capsize=3.5, capthick=1.0, zorder=4)

    bars_base = ax.bar(
        x - width / 2, base_vals, width=width, yerr=base_errs, error_kw=err_kw,
        color=pal["cloud_light"], edgecolor=pal["ink_dim"], linewidth=0.85, hatch="///",
        label="Stateless baseline", zorder=3,
    )
    bars_prop = ax.bar(
        x + width / 2, prop_vals, width=width, yerr=prop_errs, error_kw=err_kw,
        color=pal["accent"], edgecolor=pal["chart_stroke"], linewidth=0.85,
        label="Memory-augmented (Ours)", zorder=3,
    )

    # Baseline labels cleanly above error caps (far below 82% line)
    for bar, val, err in zip(bars_base, base_vals, base_errs):
        cx = bar.get_x() + bar.get_width() / 2
        ax.text(cx, val + err + 2.4, f"{val:.0f}%", ha="center", va="bottom",
                fontsize=12, color=pal["ink_muted"], zorder=5)

    # Proposed bar labels cleanly INSIDE the solid bar top (zero collision with 82% dashed line!)
    for bar, val, err in zip(bars_prop, prop_vals, prop_errs):
        cx = bar.get_x() + bar.get_width() / 2
        ax.text(cx, val - err - 3.0, f"{val:.0f}%", ha="center", va="top",
                fontsize=12.5, fontweight="bold", color="#FFFFFF", zorder=5)

    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=12.5, color=pal["ink_secondary"])
    ax.set_ylabel("Task success rate (%)", fontsize=13, color=pal["ink_muted"], labelpad=8)
    ax.set_ylim(0, 108)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"], fontsize=12, color=pal["ink_muted"])
    ax.set_xlim(-0.55, len(categories) - 0.35)

    # Horizontal dashed reference line using secondary accent
    ax.axhline(y=82.0, color=pal["secondary"], linestyle="--", linewidth=1.35, zorder=2)
    ax.text(
        len(categories) - 0.38, 84.5, "Human teleop (82%)",
        ha="right", va="bottom", fontsize=12, fontweight="medium", color=pal["secondary"],
        bbox=dict(facecolor=pal["canvas"], edgecolor="none", pad=1.2), zorder=4,
    )

    ax.set_title(
        "Success rate across 4 long-horizon tabletop tasks",
        loc="left", fontsize=14.5, fontweight="bold", color=pal["ink_primary"], pad=26,
    )
    ax.legend(
        loc="upper left", bbox_to_anchor=(-0.01, 1.075), ncol=2, frameon=False,
        fontsize=12, handlelength=1.4, handleheight=0.9, columnspacing=1.6,
        labelcolor=pal["ink_secondary"],
    )

    plt.tight_layout(pad=0.6)
    out = ASSET_ROOT / f"{pal['id']}_{pal['slug']}_chart.png"
    fig.savefig(out, dpi=300, facecolor=pal["canvas"], pad_inches=0.08)
    plt.close(fig)
    return out


def build_deck_for_palette(pal: dict) -> Path:
    arch_png = generate_themed_svg(pal)
    chart_png = generate_themed_chart(pal)

    prs = Presentation()
    prs.slide_width = T.SLIDE_WIDTH
    prs.slide_height = T.SLIDE_HEIGHT

    # ---------- SLIDE 1: COVER ----------
    s1 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s1, pal["canvas"])

    cx_left, cy_top, size = 9.05, 1.55, 3.55
    add_rect(s1, cx_left, cy_top, size, size, pal["card"], pal["border"], 1.0)
    add_oval(s1, cx_left + 0.42, cy_top + 0.42, size - 0.84, size - 0.84, None, pal["border_strong"], 1.0)
    add_oval(s1, cx_left + 0.92, cy_top + 0.92, size - 1.84, size - 1.84, pal["accent_tint"], pal["accent"], 1.25)
    add_oval(s1, cx_left + size / 2 - 0.14, cy_top + size / 2 - 0.14, 0.28, 0.28, pal["accent"], None)
    add_rect(s1, cx_left + 0.15, cy_top + size / 2, size - 0.30, 0.011, pal["border"], None)
    add_rect(s1, cx_left + size / 2, cy_top + 0.15, 0.011, size - 0.30, pal["border"], None)
    add_oval(s1, cx_left + size - 0.56, cy_top + 0.98, 0.20, 0.20, pal["secondary"], None)
    add_text(s1, cx_left, cy_top + size + 0.14, size, 0.26, f"OPTION {pal['id']} · {pal['name'].upper()}",
             font=T.FONTS["mono"], size_pt=10.5, color_hex=pal["ink_muted"], align=PP_ALIGN.RIGHT)

    add_text(s1, T.MARGIN_LEFT_IN, 0.95, 7.90, 0.28, f"PALETTE {pal['id']}  ·  {pal['tag']}",
             font=T.FONTS["mono"], size_pt=14, color_hex=pal["accent_deep"], spc="60")

    tb = s1.shapes.add_textbox(Inches(T.MARGIN_LEFT_IN), Inches(1.55), Inches(7.94), Inches(2.35))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]
    p.line_spacing = 1.15
    r1 = p.add_run(); r1.text = "Memory-Augmented VLA\n"
    r1.font.name = T.FONTS["sans"]; r1.font.size = Pt(40); r1.font.bold = True; r1.font.color.rgb = rgb(pal["ink_primary"])
    r2 = p.add_run(); r2.text = "for long-horizon robotic manipulation under partial observability."
    r2.font.name = T.FONTS["serif"]; r2.font.size = Pt(31); r2.font.color.rgb = rgb(pal["ink_primary"])

    add_text(s1, T.MARGIN_LEFT_IN, 4.18, 6.92, 0.85,
             "Evaluating episodic scene-graph retrieval and latent task-state compression across four tabletop manipulation benchmarks.",
             font=T.FONTS["sans"], size_pt=18, color_hex=pal["ink_muted"], line_spacing=1.35)
    add_rect(s1, T.MARGIN_LEFT_IN, 5.75, 7.90, 0.012, pal["border"], None)
    for label, val, c1, c2 in [("AUTHOR", "Karol · 135220XX", 1, 3), ("INSTITUTION", "Informatics, ITB", 4, 6), ("DATE", "December 2026", 7, 8)]:
        add_text(s1, T.col_x(c1), 5.95, T.col_span_w(c1, c2), 0.24, label, font=T.FONTS["mono"], size_pt=12, color_hex=pal["ink_muted"])
        add_text(s1, T.col_x(c1), 6.23, T.col_span_w(c1, c2), 0.34, val, font=T.FONTS["sans"], size_pt=15, bold=True, color_hex=pal["ink_secondary"])
    add_text(s1, T.col_x(11), T.FOOTNOTE_TOP_IN, T.col_span_w(11, 12), T.FOOTNOTE_H_IN, "01 / 04",
             font=T.FONTS["mono"], size_pt=14, color_hex=pal["ink_muted"], align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

    # ---------- SLIDE 2: ARCHITECTURE ----------
    s2 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s2, pal["canvas"])
    add_header(s2, pal, "02 · System Architecture", "A latent belief bottleneck decouples memory from 10 Hz control")
    s2.shapes.add_picture(str(arch_png), Inches(T.MARGIN_LEFT_IN), Inches(1.54), width=Inches(12.0), height=Inches(4.50))

    add_text(s2, T.MARGIN_LEFT_IN, 6.17, 1.15, 0.44, "FIGURE 1", font=T.FONTS["mono"], size_pt=14, color_hex=pal["ink_muted"])
    # Caption with proper XML subscript for z_t
    cb = s2.shapes.add_textbox(Inches(T.MARGIN_LEFT_IN + 1.25), Inches(6.17), Inches(T.CONTENT_W_IN - 1.25), Inches(0.48))
    ctf = cb.text_frame; ctf.word_wrap = True
    ctf.margin_left = ctf.margin_right = ctf.margin_top = ctf.margin_bottom = Inches(0)
    cp = ctf.paragraphs[0]; cp.line_spacing = 1.22
    for text_part, is_sub in [
        ("Three-stage pipeline combining a frozen VLM encoder, an episodic scene-graph memory updated via latent belief z", False),
        ("t", True),
        (", and a 16-step diffusion policy.", False),
    ]:
        rr = cp.add_run(); rr.text = text_part
        rr.font.name = T.FONTS["sans"]; rr.font.size = Pt(13.5); rr.font.color.rgb = rgb(pal["ink_muted"])
        if is_sub:
            rr.font.italic = True
            rr._r.get_or_add_rPr().set("baseline", "-25000")
    add_footer(s2, pal, f"Palette {pal['id']}: {pal['name']}  ·  Vector diagram from standalone SVG", 2)

    # ---------- SLIDE 3: CHART + SYNTHESIS ----------
    s3 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s3, pal["canvas"])
    add_header(s3, pal, "03 · Empirical Evaluation", "Episodic memory raises long-horizon success by +18 pp")
    add_rect(s3, T.MARGIN_LEFT_IN, 1.62, 7.44, 4.78, pal["canvas"], pal["border"], 0.9, rounded=True, radius=0.02)
    s3.shapes.add_picture(str(chart_png), Inches(T.MARGIN_LEFT_IN + 0.14), Inches(1.86), width=Inches(7.16))

    syn_left, syn_w = 8.42, T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - 8.42
    add_text(s3, syn_left, 1.66, syn_w, 0.26, "KEY TAKEAWAYS", font=T.FONTS["mono"], size_pt=14, color_hex=pal["accent_deep"])
    y = 2.08
    for idx, (num, lead, body) in enumerate([
        ("01", "Largest gains on occlusion.", "+22 pp on nested sorting where wrist views lose the target."),
        ("02", "Tighter run variance.", "Seed-to-seed error bars drop from ±5.8% to ±3.1%."),
        ("03", "Zero latency penalty.", "Async graph lookup keeps control loop at 10 Hz."),
    ]):
        if idx > 0:
            add_rect(s3, syn_left, y - 0.18, syn_w, 0.011, pal["border"], None)
        tb = s3.shapes.add_textbox(Inches(syn_left), Inches(y), Inches(syn_w), Inches(1.18))
        tf = tb.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
        p1 = tf.paragraphs[0]; p1.space_after = Pt(4); p1.line_spacing = 1.15
        rn = p1.add_run(); rn.text = f"{num}  "; rn.font.name = T.FONTS["mono"]; rn.font.size = Pt(14); rn.font.color.rgb = rgb(pal["accent"])
        rl = p1.add_run(); rl.text = lead; rl.font.name = T.FONTS["sans"]; rl.font.size = Pt(18); rl.font.bold = True; rl.font.color.rgb = rgb(pal["ink_primary"])
        p2 = tf.add_paragraph(); p2.line_spacing = 1.28
        rb = p2.add_run(); rb.text = body; rb.font.name = T.FONTS["sans"]; rb.font.size = Pt(18); rb.font.color.rgb = rgb(pal["ink_secondary"])
        y += 1.50
    add_footer(s3, pal, "Illustrative calibration benchmark (n = 50 rollouts × 3 seeds). Error bars show ±1 SD.", 3)

    # ---------- SLIDE 4: MATRIX ----------
    s4 = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(s4, pal["canvas"])
    add_header(s4, pal, "04 · Related Work Matrix", "Existing VLA policies lack explicit memory at real-time control rates")

    headers = ["Method", "Episodic\nMemory", "Latent State\nCompression", "Occlusion\nRobustness", "Control\nFrequency"]
    rows = [
        ("RT-2 (Brohan et al., 2023)", "✗", "✗", "Low", "3 Hz"),
        ("Octo (Ghosh et al., 2024)", "✗", "✓", "Moderate", "5 Hz"),
        ("OpenVLA (Kim et al., 2024)", "✗", "✗", "Moderate", "5 Hz"),
        ("MemVLA-Base (Ablation)", "✓", "✗", "High", "8 Hz"),
        ("Memory-VLA + Belief (Ours)", "✓", "✓", "Very High", "10 Hz"),
    ]
    row_h = [0.72, 0.70, 0.70, 0.70, 0.70, 0.78]
    col_w = [4.08, 1.92, 2.08, 2.08, 1.84]
    tshape = s4.shapes.add_table(6, 5, Inches(T.MARGIN_LEFT_IN), Inches(1.72), Inches(T.CONTENT_W_IN), Inches(sum(row_h)))
    tbl = tshape.table
    clear_table_style(tbl)
    for ci, cw in enumerate(col_w): tbl.columns[ci].width = Inches(cw)
    for ri, rh in enumerate(row_h): tbl.rows[ri].height = Inches(rh)

    for ci, htext in enumerate(headers):
        cell = tbl.cell(0, ci)
        cell.fill.solid(); cell.fill.fore_color.rgb = rgb(pal["card"])
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.18); cell.margin_right = Inches(0.14)
        set_cell_borders(cell, top=(pal["border_strong"], 1.2), bottom=(pal["border_strong"], 1.2))
        p = cell.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER; p.line_spacing = 1.15
        r = p.add_run(); r.text = htext; r.font.name = T.FONTS["sans"]; r.font.size = Pt(14.5); r.font.bold = True; r.font.color.rgb = rgb(pal["ink_primary"])

    for r_idx, rvals in enumerate(rows):
        is_prop = r_idx == len(rows) - 1
        ri = r_idx + 1
        for ci, val in enumerate(rvals):
            cell = tbl.cell(ri, ci)
            cell.fill.solid(); cell.fill.fore_color.rgb = rgb(pal["accent_tint"] if is_prop else pal["canvas"])
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.18); cell.margin_right = Inches(0.14)
            set_cell_borders(
                cell,
                top=(pal["accent"], 1.1) if is_prop else None,
                bottom=(pal["accent"], 1.4) if is_prop else (pal["border"], 0.9),
            )
            p = cell.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = p.add_run(); r.text = val
            if val == "✓":
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(19); r.font.bold = True
                r.font.color.rgb = rgb(pal["accent_deep"] if is_prop else pal["positive"])
            elif val == "✗":
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(17); r.font.color.rgb = rgb(pal["ink_dim"])
            elif ci == 4:
                r.font.name = T.FONTS["mono"]; r.font.size = Pt(16); r.font.bold = is_prop
                r.font.color.rgb = rgb(pal["ink_primary"] if is_prop else pal["ink_secondary"])
            else:
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(16 if ci == 0 else 15.5); r.font.bold = is_prop
                r.font.color.rgb = rgb(pal["ink_primary"] if is_prop else pal["ink_secondary"])

    add_text(s4, T.MARGIN_LEFT_IN, 6.24, T.CONTENT_W_IN, 0.30,
             "✓  Supported natively     ✗  Not supported     Highlighted row indicates the proposed capstone architecture.",
             font=T.FONTS["sans"], size_pt=13, color_hex=pal["ink_muted"])
    add_footer(s4, pal, f"Palette {pal['id']}: {pal['name']}  ·  Control rate measured on RTX 4090.", 4)

    out_pptx = OUT_ROOT / f"{pal['id']}_{pal['slug']}.pptx"
    prs.save(str(out_pptx))
    print(f"Saved: {out_pptx.name} ({out_pptx.stat().st_size:,} bytes)")
    return out_pptx


def main() -> None:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    ASSET_ROOT.mkdir(parents=True, exist_ok=True)
    for pal in PALETTES:
        build_deck_for_palette(pal)


if __name__ == "__main__":
    main()
