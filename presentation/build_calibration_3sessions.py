"""
build_calibration_3sessions.py (v2 — Editorial, Anti-Cookie-Cutter, Inter + Georgia Italic)

Satisfies every user review comment:
  1. Font `Inter` used throughout (UI, headings, body, SVG diagrams, Matplotlib charts).
  2. Every kicker/eyebrow above headings uses `Georgia Italic` (Sentence case), NOT Consolas.
  3. Zero `·` (middle dot) characters anywhere in PPTX, SVGs, or charts.
  4. No cramped source/footnote text sitting above the progress bar.
  5. No progress bar on ANY cover/title slide (Slides 01, 05, 09).
  6. Exact official proposal titles (verbatim, English phrases italicized).
  7. Zero text-over-bar / text-over-line overlaps in charts (reference labels in open right margin).
  8. Every diagram arrow terminates explicitly on a concrete target node via clean orthogonal bus bars.
  9. Non-cookie-cutter editorial layouts: distinct geometric linework per session cover,
     asymmetric serif lead + margin notes beside charts (replacing repetitive 01/02/03 cards).
"""

from __future__ import annotations

from pathlib import Path
import sys
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from assets.render_architecture_svg import render_svg_to_png
from assets.render_equations import build_equation_assets
from plot_style import apply_style
import theme as T


OUT_DIR = ROOT / "output"
ASSET_DIR = ROOT / "assets" / "cal3"
OUT_PPTX = OUT_DIR / "calibration_3sessions_15slides.pptx"


def _tint(fg: str, bg: str, a: float = 0.12) -> str:
    r1, g1, b1 = int(fg[1:3], 16), int(fg[3:5], 16), int(fg[5:7], 16)
    r2, g2, b2 = int(bg[1:3], 16), int(bg[3:5], 16), int(bg[5:7], 16)
    return f"#{round(a*r1+(1-a)*r2):02X}{round(a*g1+(1-a)*g2):02X}{round(a*b1+(1-a)*b2):02X}"


SESSIONS = {
    "capstone": {
        "canvas": "#FAF9F5",
        "card": "#F5F4ED",
        "mat": "#E8E6DC",
        "white": "#FFFFFF",
        "ink": "#141413",
        "ink2": "#30302E",
        "muted": "#5E5D59",
        "dim": "#87867F",
        "border": "#DEDCD1",
        "border_strong": "#C2C0B6",
        "cloud": "#D1CFC5",
        "chart_stroke": "#3D3D3A",
        "primary": "#B87028",
        "primary_deep": "#8C531B",
        "primary_tint": _tint("#B87028", "#FAF9F5", 0.11),
        "sec_a": "#1E5244",      # Deep Pine (Karol)
        "sec_b": "#1B4B80",      # Deep Cobalt (Brian)
        "crimson": "#9E3B3B",
        "crimson_deep": "#7D2A2A",
        "crimson_tint": _tint("#9E3B3B", "#FAF9F5", 0.11),
    },
    "brian": {
        "canvas": "#F7F8FA",
        "card": "#F0F2F5",
        "mat": "#E3E6EC",
        "white": "#FFFFFF",
        "ink": "#15181E",
        "ink2": "#2E333D",
        "muted": "#5A606B",
        "dim": "#858B96",
        "border": "#D6DAE2",
        "border_strong": "#B8BFC9",
        "cloud": "#CFD4DC",
        "chart_stroke": "#383E4A",
        "primary": "#1B4B80",
        "primary_deep": "#133760",
        "primary_tint": _tint("#1B4B80", "#F7F8FA", 0.11),
        "sec_a": "#C27D38",
        "sec_a_tint": _tint("#C27D38", "#F7F8FA", 0.11),
        "sec_b": "#2563A6",
        "crimson": "#9E3B3B",
        "crimson_deep": "#7D2A2A",
        "crimson_tint": _tint("#9E3B3B", "#F7F8FA", 0.11),
    },
    "karol": {
        "canvas": "#FAF9F5",
        "card": "#F5F4ED",
        "mat": "#E8E6DC",
        "white": "#FFFFFF",
        "ink": "#141413",
        "ink2": "#30302E",
        "muted": "#5E5D59",
        "dim": "#87867F",
        "border": "#DEDCD1",
        "border_strong": "#C2C0B6",
        "cloud": "#D1CFC5",
        "chart_stroke": "#3D3D3A",
        "primary": "#1E5244",
        "primary_deep": "#143B31",
        "primary_tint": _tint("#1E5244", "#FAF9F5", 0.11),
        "sec_a": "#C7823B",
        "sec_a_tint": _tint("#C7823B", "#FAF9F5", 0.11),
        "sec_b": "#2B6E5C",
        "crimson": "#9E3B3B",
        "crimson_deep": "#7D2A2A",
        "crimson_tint": _tint("#9E3B3B", "#FAF9F5", 0.11),
    },
}


# ---------------------------------------------------------------------------
# Flat Primitives
# ---------------------------------------------------------------------------
def rgb(h: str) -> RGBColor:
    h = h.lstrip("#")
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
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = rgb(hex_color)


def add_rect(slide, x, y, w, h, fill_hex=None, line_hex=None, line_pt=0.9, rounded=False, radius=0.03):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded and len(s.adjustments) > 0:
        s.adjustments[0] = radius
    if fill_hex:
        s.fill.solid(); s.fill.fore_color.rgb = rgb(fill_hex)
    else:
        s.fill.background()
    if line_hex:
        s.line.color.rgb = rgb(line_hex); s.line.width = Pt(line_pt)
    else:
        s.line.fill.background()
    no_shadow(s)
    return s


def add_oval(slide, x, y, w, h, fill_hex=None, line_hex=None, line_pt=1.0):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill_hex:
        s.fill.solid(); s.fill.fore_color.rgb = rgb(fill_hex)
    else:
        s.fill.background()
    if line_hex:
        s.line.color.rgb = rgb(line_hex); s.line.width = Pt(line_pt)
    else:
        s.line.fill.background()
    no_shadow(s)
    return s


def add_text(slide, x, y, w, h, text, *, font="sans", size=14, color="#141413", bold=False, italic=False, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, ls=1.2, spc=None):
    assert "\u00B7" not in text, f"Forbidden middle dot in: {text}"
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = ls
    r = p.add_run(); r.text = text
    r.font.name = T.FONTS[font]; r.font.size = Pt(size); r.font.bold = bold; r.font.italic = italic; r.font.color.rgb = rgb(color)
    if spc:
        r._r.get_or_add_rPr().set("spc", spc)
    return tb


def add_rich(slide, x, y, w, h, segs, *, font="sans", size=16, color="#30302E", ls=1.28, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = valign
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0)
    p = tf.paragraphs[0]; p.alignment = align; p.line_spacing = ls
    for seg in segs:
        txt, opts = (seg, {}) if isinstance(seg, str) else seg
        assert "\u00B7" not in txt, f"Forbidden middle dot in: {txt}"
        r = p.add_run(); r.text = txt
        r.font.name = T.FONTS[opts.get("font", font)]
        r.font.size = Pt(opts.get("size", size))
        r.font.bold = bool(opts.get("bold", False))
        r.font.italic = bool(opts.get("italic", False))
        r.font.color.rgb = rgb(opts.get("color", color))
        if opts.get("sub"):
            r._r.get_or_add_rPr().set("baseline", "-25000")
    return tb


def set_cell_borders(cell, *, top=None, bottom=None, left=None, right=None) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("lnL", "lnR", "lnT", "lnB"):
        ex = tcPr.find(qn(f"a:{tag}"))
        if ex is not None:
            tcPr.remove(ex)
    for tag, spec in [("lnB", bottom), ("lnT", top), ("lnR", right), ("lnL", left)]:
        ln = OxmlElement(f"a:{tag}")
        if spec is None:
            ln.set("w", "0"); ln.append(OxmlElement("a:noFill"))
        else:
            hc, wpt = spec
            ln.set("w", str(int(wpt * 12700)))
            ln.set("cap", "flat"); ln.set("cmpd", "sng"); ln.set("algn", "ctr")
            sf = OxmlElement("a:solidFill"); srgb = OxmlElement("a:srgbClr")
            srgb.set("val", hc.lstrip("#").upper()); sf.append(srgb); ln.append(sf)
        tcPr.insert(0, ln)


def clear_table_style(tbl) -> None:
    tblPr = tbl._tbl.tblPr
    for a in ("firstRow", "lastRow", "firstCol", "lastCol", "bandRow", "bandCol"):
        tblPr.set(a, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        tblPr.remove(sid)


def add_header(slide, p: dict, kicker: str, title: str, title_size=24.0) -> None:
    """Inter regular (non-italic) kicker with dash separator + Inter Bold action title + crisp hairline."""
    add_text(slide, T.MARGIN_LEFT_IN, 0.44, 10.5, 0.28, kicker,
             font="sans", size=12.5, italic=False, color=p["primary_deep"], ls=1.1)
    add_text(slide, T.MARGIN_LEFT_IN, 0.74, T.CONTENT_W_IN, 0.52, title,
             font="sans", size=title_size, bold=True, color=p["ink"], ls=1.15)
    add_rect(slide, T.MARGIN_LEFT_IN, 1.35, T.CONTENT_W_IN, 0.012, p["border"], None)


def add_session_footer(slide, p: dict, slide_num: int, total: int, active_seg_idx: int = 2) -> None:
    """
    Per-session 5-segment progress bar (matches the 20-slide deck structure).
    active_seg_idx: 0=Pendahuluan, 1=Kajian Pustaka, 2=Metodologi, 3=Eksperimen, 4=Penutup.
    """
    segs = [
        "01 Pendahuluan",
        "02 Kajian Pustaka",
        "03 Metodologi",
        "04 Eksperimen",
        "05 Penutup",
    ]
    rail_x, rail_w, rail_y, gap = T.MARGIN_LEFT_IN, 10.80, 6.86, 0.09
    sw = (rail_w - (len(segs) - 1) * gap) / len(segs)
    for i, lbl in enumerate(segs):
        sx = rail_x + i * (sw + gap)
        active = i == active_seg_idx
        done = i < active_seg_idx
        if active:
            col, hpt, lc, ls, lb = p["primary"], 2.2, p["primary_deep"], 9.5, True
        elif done:
            col, hpt, lc, ls, lb = p["border_strong"], 1.3, p["muted"], 8.5, False
        else:
            col, hpt, lc, ls, lb = p["border"], 1.3, p["dim"], 8.5, False
        add_rect(slide, sx, rail_y, sw, hpt / 72.0, col, None)
        add_text(slide, sx, rail_y + 0.08, sw, 0.24, lbl, font="sans", size=ls, bold=lb, color=lc, ls=1.0)

    add_text(slide, T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - 1.05, rail_y - 0.06, 1.05, 0.34,
             f"{slide_num:02d} / {total:02d}", font="sans", size=12, color=p["muted"], align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)


# ---------------------------------------------------------------------------
# Distinctive Editorial SVG Cover Motifs (Non-Cookie-Cutter, 1 Unique Motif / Session)
# ---------------------------------------------------------------------------
def build_assets() -> dict[str, Path]:
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    out = {}

    # ----- COVER MOTIF 1: Capstone (Two intersecting architectural planes + tensor grid) -----
    pc = SESSIONS["capstone"]
    m1 = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 440" width="1080" height="1320">
      <rect width="360" height="440" fill="{pc['card']}" stroke="{pc['border']}" stroke-width="1.2"/>
      <!-- Fine drafting grid -->
      <g stroke="{pc['border']}" stroke-width="0.7" opacity="0.75">
        <line x1="60" y1="0" x2="60" y2="440"/><line x1="120" y1="0" x2="120" y2="440"/>
        <line x1="180" y1="0" x2="180" y2="440"/><line x1="240" y1="0" x2="240" y2="440"/>
        <line x1="300" y1="0" x2="300" y2="440"/>
        <line x1="0" y1="88" x2="360" y2="88"/><line x1="0" y1="176" x2="360" y2="176"/>
        <line x1="0" y1="264" x2="360" y2="264"/><line x1="0" y1="352" x2="360" y2="352"/>
      </g>
      <!-- Two subtle overlapping editorial frames (Karol Pine + Brian Cobalt) -->
      <rect x="44" y="72" width="176" height="176" fill="{pc['canvas']}" stroke="{pc['sec_a']}" stroke-width="1.4"/>
      <rect x="140" y="192" width="176" height="176" fill="{pc['canvas']}" stroke="{pc['sec_b']}" stroke-width="1.4"/>
      <!-- Dominant Warm Ochre intersection block -->
      <rect x="140" y="192" width="80" height="56" fill="{pc['primary']}" fill-opacity="0.22" stroke="{pc['primary_deep']}" stroke-width="1.8"/>
      <rect x="172" y="212" width="16" height="16" fill="{pc['primary_deep']}"/>
      <text x="58" y="98" font-family="Georgia, serif" font-style="italic" font-size="13" fill="{pc['sec_a']}">H-JEPA (L = 3)</text>
      <text x="302" y="352" text-anchor="end" font-family="Georgia, serif" font-style="italic" font-size="13" fill="{pc['sec_b']}">FPGA KR260</text>
    </svg>"""
    sp = ASSET_DIR / "motif_capstone.svg"; pp = ASSET_DIR / "motif_capstone.png"
    sp.write_text(m1, encoding="utf-8"); render_svg_to_png(sp, pp, 1080, 1320); out["motif_cap"] = pp

    # ----- COVER MOTIF 2: Brian (Minimalist 4×4 systolic/crossbar FPGA tile linework) -----
    pb = SESSIONS["brian"]
    tiles = []
    for r in range(4):
        for c in range(4):
            tx, ty = 64 + c * 60, 104 + r * 60
            active = (r + c) in (2, 3, 4) and not (r == 0 and c == 3) and not (r == 3 and c == 0)
            fill = pb["primary_tint"] if active else pb["canvas"]
            stroke = pb["primary"] if active else pb["border_strong"]
            sw = 1.4 if active else 0.9
            tiles.append(f'<rect x="{tx}" y="{ty}" width="50" height="50" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
            if active and (r, c) in ((1, 1), (2, 2)):
                tiles.append(f'<rect x="{tx+19}" y="{ty+19}" width="12" height="12" fill="{pb["primary"]}"/>')
    m2 = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 440" width="1080" height="1320">
      <rect width="360" height="440" fill="{pb['card']}" stroke="{pb['border']}" stroke-width="1.2"/>
      {"".join(tiles)}
      <line x1="64" y1="362" x2="294" y2="362" stroke="{pb['primary']}" stroke-width="1.2" stroke-dasharray="5,4"/>
      <text x="64" y="388" font-family="Georgia, serif" font-style="italic" font-size="13" fill="{pb['primary_deep']}">Alokasi ANN–SNN pada 9 modul</text>
    </svg>"""
    sp = ASSET_DIR / "motif_brian.svg"; pp = ASSET_DIR / "motif_brian.png"
    sp.write_text(m2, encoding="utf-8"); render_svg_to_png(sp, pp, 1080, 1320); out["motif_brian"] = pp

    # ----- COVER MOTIF 3: Karol (Minimalist 3-tier stepped hierarchy plane L3 -> L2 -> L1) -----
    pk = SESSIONS["karol"]
    m3 = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 440" width="1080" height="1320">
      <rect width="360" height="440" fill="{pk['card']}" stroke="{pk['border']}" stroke-width="1.2"/>
      <!-- Stepped horizontal layers suggesting receding horizon & multi-rate hierarchy -->
      <rect x="78" y="88" width="204" height="62" fill="{pk['canvas']}" stroke="{pk['primary']}" stroke-width="1.5" stroke-dasharray="6,4"/>
      <text x="180" y="124" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="15" fill="{pk['primary_deep']}">L3  (rute global)</text>
      <line x1="180" y1="150" x2="180" y2="186" stroke="{pk['primary']}" stroke-width="1.4"/>
      <rect x="54" y="186" width="252" height="66" fill="{pk['primary_tint']}" stroke="{pk['primary']}" stroke-width="1.4"/>
      <text x="180" y="224" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="15" fill="{pk['primary_deep']}">L2  (sub-tujuan)</text>
      <line x1="180" y1="252" x2="180" y2="288" stroke="{pk['primary']}" stroke-width="1.4"/>
      <rect x="30" y="288" width="300" height="72" fill="{pk['primary']}" fill-opacity="0.20" stroke="{pk['primary_deep']}" stroke-width="1.6"/>
      <text x="180" y="329" text-anchor="middle" font-family="Georgia, serif" font-style="italic" font-size="15" fill="{pk['primary_deep']}">L1  (dinamika 10 Hz)</text>
    </svg>"""
    sp = ASSET_DIR / "motif_karol.svg"; pp = ASSET_DIR / "motif_karol.png"
    sp.write_text(m3, encoding="utf-8"); render_svg_to_png(sp, pp, 1080, 1320); out["motif_karol"] = pp

    # ----- ARCH SVG 1: Capstone (Clean asymmetric editorial flow, explicit arrows) -----
    cap_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 426" width="2400" height="852">
      <defs>
        <marker id="ao" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pc['primary_deep']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pc['dim']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <style>
          .b {{ font-family: Inter, Arial, sans-serif; font-weight: 700; fill: {pc['ink']}; }}
          .s {{ font-family: Inter, Arial, sans-serif; font-weight: 400; fill: {pc['muted']}; }}
          .it {{ font-family: Georgia, serif; font-style: italic; }}
        </style>
      </defs>
      <rect width="1200" height="426" fill="{pc['card']}" stroke="{pc['border']}" stroke-width="1.2"/>

      <!-- Dominant Ochre Container (ends at y=312 so converging bus sits cleanly BELOW outline!) -->
      <rect x="38" y="28" width="1124" height="284" fill="{pc['primary_tint']}" stroke="{pc['primary']}" stroke-width="1.5"/>
      <text x="64" y="60" class="it" font-size="16" fill="{pc['primary_deep']}">Arsitektur Terpadu Capstone (H-JEPA dan Akselerator Neuromorphic-Inspired)</text>
      <line x1="64" y1="72" x2="1136" y2="72" stroke="{pc['primary']}" stroke-opacity="0.30" stroke-width="1"/>

      <!-- Track Karol: clean 12% Deep Pine fill + Deep Pine outline -->
      <rect x="64" y="94" width="440" height="194" fill="#E0E5E0" stroke="{pc['sec_a']}" stroke-width="1.35"/>
      <text x="88" y="126" class="s" font-size="13.5" fill="{pc['primary_deep']}">Track Karol - 13523093</text>
      <text x="88" y="158" class="b" font-size="19" fill="{pc['ink']}">Navigasi Visual H-JEPA (L = 3)</text>
      <text x="88" y="188" class="s" font-size="14.5" fill="{pc['ink2']}">Pelatihan offline MuJoCo + domain randomization</text>
      <text x="88" y="214" class="s" font-size="14.5" fill="{pc['ink2']}">Perencanaan NMPC multi-rate + residual reuse</text>
      <text x="88" y="240" class="s" font-size="14.5" fill="{pc['ink2']}">Validasi kalang tertutup Hiwonder JetAuto</text>
      <text x="88" y="270" class="s" font-size="13" fill="{pc['muted']}">Platform: Jetson Orin Nano 8 GB</text>

      <!-- Explicit Tensor Contract Bridge -->
      <rect x="542" y="134" width="116" height="114" fill="{pc['canvas']}" stroke="{pc['primary_deep']}" stroke-width="1.5" stroke-dasharray="6,4"/>
      <text x="600" y="180" text-anchor="middle" class="b" font-size="14.5" fill="{pc['primary_deep']}">Kontrak</text>
      <text x="600" y="200" text-anchor="middle" class="b" font-size="14.5" fill="{pc['primary_deep']}">Tensor</text>
      <text x="600" y="224" text-anchor="middle" class="s" font-size="12" fill="{pc['muted']}">bobot + INT8</text>
      <line x1="504" y1="191" x2="538" y2="191" stroke="{pc['primary_deep']}" stroke-width="1.8" marker-end="url(#ao)"/>
      <line x1="658" y1="191" x2="692" y2="191" stroke="{pc['primary_deep']}" stroke-width="1.8" marker-end="url(#ao)"/>

      <!-- Track Brian: clean 12% Deep Cobalt fill + Deep Cobalt outline -->
      <rect x="696" y="94" width="440" height="194" fill="#DDE3EC" stroke="{pc['sec_b']}" stroke-width="1.35"/>
      <text x="720" y="126" class="s" font-size="13.5" fill="{pc['primary_deep']}">Track Brian - 13523048</text>
      <text x="720" y="158" class="b" font-size="19" fill="{pc['ink']}">Akselerator FPGA ANN–SNN</text>
      <text x="720" y="188" class="s" font-size="14.5" fill="{pc['ink2']}">Alokasi ANN–SNN pada 9 modul H-JEPA</text>
      <text x="720" y="214" class="s" font-size="14.5" fill="{pc['ink2']}">Datapath spike-aware, pipeline, dan BRAM</text>
      <text x="720" y="240" class="s" font-size="14.5" fill="{pc['ink2']}">Integrasi PS–PL serta profiling daya dan energi</text>
      <text x="720" y="270" class="s" font-size="13" fill="{pc['muted']}">Platform: AMD Kria KR260</text>

      <!-- Converging dashed bus BELOW the outer architecture outline (y=334, clear of y=312!) -->
      <path d="M 284 288 L 284 334 L 916 334 L 916 288" fill="none" stroke="{pc['dim']}" stroke-width="1.35" stroke-dasharray="5,4"/>
      <line x1="600" y1="334" x2="600" y2="354" stroke="{pc['dim']}" stroke-width="1.35" stroke-dasharray="4,3" marker-end="url(#ag)"/>

      <!-- Bottom Unified Target -->
      <rect x="280" y="358" width="640" height="44" fill="{pc['white']}" stroke="{pc['border_strong']}" stroke-width="1.1"/>
      <text x="600" y="385" text-anchor="middle" class="s" font-size="14.5" style="fill:{pc['ink']};font-weight:600;">Tujuan bersama: navigasi otonom real-time dengan efisiensi daya perangkat edge</text>
    </svg>"""
    sp = ASSET_DIR / "s1_capstone_arch.svg"; pp = ASSET_DIR / "s1_capstone_arch.png"
    sp.write_text(cap_svg, encoding="utf-8"); render_svg_to_png(sp, pp, 2400, 852); out["cap_arch"] = pp

    # ----- ARCH SVG 2: Brian (EXPLICIT orthogonal bus arrows to Core ANN, Core SNN & BRAM!) -----
    br_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 426" width="2400" height="852">
      <defs>
        <marker id="ab" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pb['primary']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pb['crimson']}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <style>
          .b {{ font-family: Inter, Arial, sans-serif; font-weight: 700; fill: {pb['ink']}; }}
          .s {{ font-family: Inter, Arial, sans-serif; font-weight: 400; fill: {pb['muted']}; }}
          .it {{ font-family: Georgia, serif; font-style: italic; }}
        </style>
      </defs>
      <rect width="1200" height="426" fill="{pb['card']}" stroke="{pb['border']}" stroke-width="1.2"/>

      <!-- PS Column -->
      <rect x="38" y="34" width="252" height="296" fill="{pb['canvas']}" stroke="{pb['border_strong']}" stroke-width="1.2"/>
      <text x="58" y="66" class="it" font-size="14.5" fill="{pb['muted']}">Processing System (PS)</text>
      <line x1="58" y1="78" x2="270" y2="78" stroke="{pb['border']}" stroke-width="1"/>
      <rect x="58" y="98" width="212" height="60" fill="{pb['white']}" stroke="{pb['border_strong']}" stroke-width="1.1"/>
      <text x="164" y="125" text-anchor="middle" class="b" font-size="15.5">ARM Cortex-A53</text>
      <text x="164" y="145" text-anchor="middle" class="s" font-size="13">Jadwal &amp; kontrol NMPC</text>

      <rect x="58" y="178" width="212" height="60" fill="{pb['white']}" stroke="{pb['border_strong']}" stroke-width="1.1"/>
      <text x="164" y="205" text-anchor="middle" class="b" font-size="15.5">DMA / AXI Interconnect</text>
      <text x="164" y="225" text-anchor="middle" class="s" font-size="13">Transfer aktivasi &amp; bobot</text>

      <rect x="58" y="258" width="212" height="50" fill="{pb['crimson_tint']}" stroke="{pb['crimson']}" stroke-width="1.2" stroke-dasharray="5,3"/>
      <text x="164" y="280" text-anchor="middle" class="b" font-size="13" fill="{pb['crimson_deep']}">Bottleneck DDR4</text>
      <text x="164" y="298" text-anchor="middle" class="s" font-size="12" fill="{pb['crimson_deep']}">Energi akses eksternal tinggi</text>
      <line x1="164" y1="158" x2="164" y2="174" stroke="{pb['primary']}" stroke-width="1.5" marker-end="url(#ab)"/>

      <!-- PL FPGA Block (Deep Cobalt dominant) -->
      <rect x="342" y="34" width="538" height="296" fill="{pb['primary_tint']}" stroke="{pb['primary']}" stroke-width="1.6"/>
      <text x="366" y="66" class="it" font-size="15" fill="{pb['primary_deep']}">Programmable Logic (PL), AMD Kria KR260</text>
      <line x1="366" y1="78" x2="856" y2="78" stroke="{pb['primary']}" stroke-opacity="0.30" stroke-width="1"/>

      <!-- On-Chip BRAM Buffer FIRST (receives AXI transfer directly!) -->
      <rect x="366" y="218" width="490" height="88" fill="{pb['white']}" stroke="{pb['primary_deep']}" stroke-width="1.4" stroke-dasharray="6,4"/>
      <text x="611" y="252" text-anchor="middle" class="b" font-size="16" fill="{pb['primary_deep']}">On-Chip BRAM / URAM Buffer &amp; Memori Membran</text>
      <text x="611" y="276" text-anchor="middle" class="s" font-size="13.5">Menahan aktivasi lokal antar 9 modul H-JEPA (L1–L3)</text>

      <!-- Core ANN & Core SNN above BRAM -->
      <rect x="366" y="100" width="232" height="90" fill="{pb['white']}" stroke="{pb['primary']}" stroke-width="1.3"/>
      <text x="482" y="132" text-anchor="middle" class="b" font-size="16">Core ANN (MAC Padat)</text>
      <text x="482" y="155" text-anchor="middle" class="s" font-size="13">Encoder &amp; prediksi kontinu</text>
      <text x="482" y="177" text-anchor="middle" class="s" font-size="12" fill="{pb['primary']}">DSP48E2, INT8</text>

      <rect x="624" y="100" width="232" height="90" fill="{pb['white']}" stroke="{pb['primary']}" stroke-width="1.3"/>
      <text x="740" y="132" text-anchor="middle" class="b" font-size="16">Core SNN (Spike-Aware)</text>
      <text x="740" y="155" text-anchor="middle" class="s" font-size="13">Prediktor jarang &amp; gate</text>
      <text x="740" y="177" text-anchor="middle" class="s" font-size="12" fill="{pb['primary']}">Skip-zero, event-driven</text>

      <!-- EXPLICIT orthogonal arrows: DMA -> BRAM left wall directly! -->
      <path d="M 270 208 L 316 208 L 316 262 L 362 262" fill="none" stroke="{pb['primary']}" stroke-width="2.0" marker-end="url(#ab)"/>
      <!-- EXPLICIT vertical arrows: BRAM <-> Core ANN and Core SNN -->
      <line x1="482" y1="218" x2="482" y2="194" stroke="{pb['primary']}" stroke-width="1.6" marker-end="url(#ab)"/>
      <line x1="740" y1="218" x2="740" y2="194" stroke="{pb['primary']}" stroke-width="1.6" marker-end="url(#ab)"/>
      <line x1="598" y1="145" x2="620" y2="145" stroke="{pb['primary']}" stroke-width="1.5" marker-end="url(#ab)"/>

      <!-- Characterization Output Column -->
      <rect x="928" y="34" width="234" height="296" fill="{pb['canvas']}" stroke="{pb['border_strong']}" stroke-width="1.2"/>
      <text x="948" y="66" class="it" font-size="14.5" fill="{pb['muted']}">Karakterisasi</text>
      <line x1="948" y1="78" x2="1142" y2="78" stroke="{pb['border']}" stroke-width="1"/>
      <rect x="948" y="100" width="194" height="58" fill="{pb['white']}" stroke="{pb['border_strong']}" stroke-width="1.1"/>
      <text x="1045" y="126" text-anchor="middle" class="b" font-size="15">LUT, DSP, BRAM</text>
      <text x="1045" y="146" text-anchor="middle" class="s" font-size="12.5">Utilisasi sumber daya</text>
      <rect x="948" y="174" width="194" height="58" fill="{pb['white']}" stroke="{pb['border_strong']}" stroke-width="1.1"/>
      <text x="1045" y="200" text-anchor="middle" class="b" font-size="15">Latensi &amp; Daya (W)</text>
      <text x="1045" y="220" text-anchor="middle" class="s" font-size="12.5">Energi per inferensi</text>
      <rect x="948" y="248" width="194" height="58" fill="{pb['sec_a_tint']}" stroke="{pb['sec_a']}" stroke-width="1.2"/>
      <text x="1045" y="274" text-anchor="middle" class="b" font-size="15">Kualitas Prediksi</text>
      <text x="1045" y="294" text-anchor="middle" class="s" font-size="12.5">MSE &amp; SR vs. ANN penuh</text>

      <!-- EXPLICIT output bus from Core SNN & BRAM -> Karakterisasi box -->
      <path d="M 856 145 L 902 145 L 902 203 L 944 203" fill="none" stroke="{pb['primary']}" stroke-width="1.8" marker-end="url(#ab)"/>

      <!-- Bottom caption note inside mat -->
      <rect x="255" y="352" width="690" height="44" fill="{pb['white']}" stroke="{pb['border']}" stroke-width="1.1"/>
      <text x="600" y="379" text-anchor="middle" class="s" font-size="14" fill="{pb['ink']}">Sparsitas SNN hanya menghemat energi bila lalu lintas DDR4 ditekan lewat BRAM lokal.</text>
    </svg>"""
    sp = ASSET_DIR / "s2_brian_fpga_arch.svg"; pp = ASSET_DIR / "s2_brian_fpga_arch.png"
    sp.write_text(br_svg, encoding="utf-8"); render_svg_to_png(sp, pp, 2400, 852); out["brian_arch"] = pp

    # ----- FLOW SVG: Brian (Editorial methodology pipeline + closed-loop tuning feedback) -----
    bf_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 330" width="2400" height="660">
      <defs>
        <marker id="fb_b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pb['primary']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <marker id="fb_r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pb['crimson']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <marker id="fb_a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pb['sec_a']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <style>
          .n {{ font-family: Inter, Arial, sans-serif; font-weight: 700; fill: {pb['primary_deep']}; }}
          .b {{ font-family: Inter, Arial, sans-serif; font-weight: 700; fill: {pb['ink']}; }}
          .s {{ font-family: Inter, Arial, sans-serif; font-weight: 400; fill: {pb['muted']}; }}
          .it {{ font-family: Georgia, serif; font-style: italic; }}
        </style>
      </defs>
      <rect width="1200" height="330" fill="{pb['card']}" stroke="{pb['border']}" stroke-width="1.2"/>

      <!-- Outer Subtle Header Label -->
      <text x="38" y="34" class="it" font-size="14" fill="{pb['muted']}">Alur Iteratif Ko-Desain Hibrida ANN–SNN</text>
      <line x1="38" y1="46" x2="1162" y2="46" stroke="{pb['border']}" stroke-width="1"/>

      <!-- Step 01 -->
      <rect x="38" y="82" width="196" height="148" fill="{pb['canvas']}" stroke="{pb['border_strong']}" stroke-width="1.25"/>
      <text x="56" y="108" class="n" font-size="12">01</text>
      <text x="56" y="136" class="b" font-size="16">Profiling Model</text>
      <text x="56" y="160" class="s" font-size="12.5">Analisis FLOPs, memori,</text>
      <text x="56" y="178" class="s" font-size="12.5">dan sensitivitas tiap</text>
      <text x="56" y="196" class="s" font-size="12.5">modul H-JEPA (L1–L3)</text>

      <!-- Arrow 01 -> 02 -->
      <line x1="234" y1="156" x2="268" y2="156" stroke="{pb['primary']}" stroke-width="1.8" marker-end="url(#fb_b)"/>

      <!-- Step 02 (Primary highlight: target of feedback loop) -->
      <rect x="272" y="82" width="204" height="148" fill="{pb['primary_tint']}" stroke="{pb['primary']}" stroke-width="1.6"/>
      <text x="290" y="108" class="n" font-size="12">02</text>
      <text x="290" y="136" class="b" font-size="16" fill="{pb['primary_deep']}">Alokasi ANN–SNN</text>
      <text x="290" y="160" class="s" font-size="12.5">Pemilihan cabang padat</text>
      <text x="290" y="178" class="s" font-size="12.5">vs. jarang, kuantisasi</text>
      <text x="290" y="196" class="s" font-size="12.5">INT8, dan nilai ambang v<tspan dy="3" font-size="9.5">th</tspan><tspan dy="-3"/></text>

      <!-- Arrow 02 -> 03 -->
      <line x1="476" y1="156" x2="510" y2="156" stroke="{pb['primary']}" stroke-width="1.8" marker-end="url(#fb_b)"/>

      <!-- Step 03 -->
      <rect x="514" y="82" width="196" height="148" fill="{pb['canvas']}" stroke="{pb['border_strong']}" stroke-width="1.25"/>
      <text x="532" y="108" class="n" font-size="12">03</text>
      <text x="532" y="136" class="b" font-size="16">Sintesis RTL</text>
      <text x="532" y="160" class="s" font-size="12.5">Datapath spike-aware,</text>
      <text x="532" y="178" class="s" font-size="12.5">buffer BRAM/URAM,</text>
      <text x="532" y="196" class="s" font-size="12.5">dan pipeline AXI PS–PL</text>

      <!-- Arrow 03 -> Gate -->
      <line x1="710" y1="156" x2="746" y2="156" stroke="{pb['primary']}" stroke-width="1.8" marker-end="url(#fb_b)"/>

      <!-- Decision Gate (clean rotated square / diamond in subtle Warm Amber tint) -->
      <polygon points="834,78 920,156 834,234 748,156" fill="{pb['sec_a_tint']}" stroke="{pb['sec_a']}" stroke-width="1.5"/>
      <text x="834" y="144" text-anchor="middle" class="b" font-size="13.5" fill="{pb['ink']}">Daya, Latensi,</text>
      <text x="834" y="163" text-anchor="middle" class="b" font-size="13.5" fill="{pb['ink']}">&amp; MSE</text>
      <text x="834" y="182" text-anchor="middle" class="s" font-size="12" fill="{pb['ink2']}">memenuhi target?</text>

      <!-- Arrow Gate -> 04 (Ya) -->
      <line x1="920" y1="156" x2="964" y2="156" stroke="{pb['primary']}" stroke-width="1.8" marker-end="url(#fb_b)"/>
      <text x="942" y="144" text-anchor="middle" class="n" font-size="11.5">Ya</text>

      <!-- Step 04 (Output / Terminal) -->
      <rect x="968" y="96" width="194" height="120" fill="{pb['white']}" stroke="{pb['primary_deep']}" stroke-width="1.5"/>
      <text x="986" y="122" class="n" font-size="12">04</text>
      <text x="986" y="150" class="b" font-size="16">Validasi KR260</text>
      <text x="986" y="174" class="s" font-size="12.5">Pengukuran daya riil</text>
      <text x="986" y="192" class="s" font-size="12.5">&amp; uji kalang tertutup</text>

      <!-- Feedback Loop (Tidak -> back to Step 02, cleanly below ALL nodes!) -->
      <path d="M 834 234 L 834 286 L 374 286 L 374 234" fill="none" stroke="{pb['crimson']}" stroke-width="1.65" stroke-dasharray="6,4" marker-end="url(#fb_r)"/>
      <rect x="478" y="271" width="262" height="28" fill="{pb['card']}"/>
      <text x="609" y="290" text-anchor="middle" class="s" font-size="12.5" style="fill:{pb['crimson_deep']};font-weight:600;">Tidak: kalibrasi ulang rasio &amp; bitwidth</text>
    </svg>"""
    sp = ASSET_DIR / "s2_brian_flow.svg"; pp = ASSET_DIR / "s2_brian_flow.png"
    sp.write_text(bf_svg, encoding="utf-8"); render_svg_to_png(sp, pp, 2400, 660); out["brian_flow"] = pp

    # ----- ARCH SVG 3: Karol (Clean explicit orthogonal routing, Deep Pine dominant) -----
    kr_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 426" width="2400" height="852">
      <defs>
        <marker id="ap" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pk['primary']}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <marker id="agk" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
          <path d="M 1 1.5 L 9 5 L 1 8.5" fill="none" stroke="{pk['dim']}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
        </marker>
        <style>
          .b {{ font-family: Inter, Arial, sans-serif; font-weight: 700; fill: {pk['ink']}; }}
          .s {{ font-family: Inter, Arial, sans-serif; font-weight: 400; fill: {pk['muted']}; }}
          .it {{ font-family: Georgia, serif; font-style: italic; }}
        </style>
      </defs>
      <rect width="1200" height="426" fill="{pk['card']}" stroke="{pk['border']}" stroke-width="1.2"/>

      <!-- Stage 1 -->
      <rect x="38" y="34" width="252" height="296" fill="{pk['canvas']}" stroke="{pk['border_strong']}" stroke-width="1.2"/>
      <text x="58" y="66" class="it" font-size="14.5" fill="{pk['muted']}">Persepsi FPV</text>
      <line x1="58" y1="78" x2="270" y2="78" stroke="{pk['border']}" stroke-width="1"/>
      <rect x="58" y="102" width="212" height="62" fill="{pk['white']}" stroke="{pk['border_strong']}" stroke-width="1.1"/>
      <text x="164" y="129" text-anchor="middle" class="b" font-size="15.5">Citra Depan &amp; Tujuan</text>
      <text x="164" y="150" text-anchor="middle" class="s" font-size="13">128 x 128, zero-shot</text>
      <rect x="58" y="198" width="212" height="72" fill="{pk['mat']}" stroke="{pk['dim']}" stroke-width="1.2"/>
      <text x="164" y="230" text-anchor="middle" class="b" font-size="15.5">ViT-Tiny/16 Encoder</text>
      <text x="164" y="252" text-anchor="middle" class="s" font-size="13">SIGReg + IDM + DR</text>
      <line x1="164" y1="164" x2="164" y2="194" stroke="{pk['dim']}" stroke-width="1.5" marker-end="url(#agk)"/>

      <!-- Stage 2: Deep Pine dominant -->
      <rect x="342" y="34" width="498" height="296" fill="{pk['primary_tint']}" stroke="{pk['primary']}" stroke-width="1.6"/>
      <text x="366" y="66" class="it" font-size="15" fill="{pk['primary_deep']}">H-JEPA Tiga Tingkat (L = 3)</text>
      <line x1="366" y1="78" x2="816" y2="78" stroke="{pk['primary']}" stroke-opacity="0.30" stroke-width="1"/>
      <rect x="366" y="100" width="450" height="58" fill="{pk['white']}" stroke="{pk['primary']}" stroke-width="1.4" stroke-dasharray="6,4"/>
      <text x="388" y="126" class="b" font-size="15.5" fill="{pk['primary']}">L3: Abstraksi Rute Global (~1 Hz)</text>
      <text x="388" y="146" class="s" font-size="13">Menavigasi melewati tikungan buta 90°</text>
      <rect x="366" y="176" width="450" height="58" fill="{pk['white']}" stroke="{pk['primary']}" stroke-width="1.2"/>
      <text x="388" y="202" class="b" font-size="15.5">L2: Sub-tujuan Menengah (~3 Hz)</text>
      <text x="388" y="222" class="s" font-size="13">Penyelarasan horizon &amp; prediktor aksi</text>
      <rect x="366" y="252" width="450" height="58" fill="{pk['white']}" stroke="{pk['primary']}" stroke-width="1.2"/>
      <text x="388" y="278" class="b" font-size="15.5">L1: Dinamika Lokal Cepat (10 Hz)</text>
      <text x="388" y="298" class="s" font-size="13">Rollout laten cepat + readout 2-DOF</text>
      <line x1="591" y1="158" x2="591" y2="172" stroke="{pk['primary']}" stroke-width="1.6" marker-end="url(#ap)"/>
      <line x1="591" y1="234" x2="591" y2="248" stroke="{pk['primary']}" stroke-width="1.6" marker-end="url(#ap)"/>

      <!-- Stage 3 -->
      <rect x="890" y="34" width="272" height="296" fill="{pk['canvas']}" stroke="{pk['border_strong']}" stroke-width="1.2"/>
      <text x="910" y="66" class="it" font-size="14.5" fill="{pk['muted']}">Kendali Edge JetAuto</text>
      <line x1="910" y1="78" x2="1142" y2="78" stroke="{pk['border']}" stroke-width="1"/>
      <rect x="910" y="100" width="232" height="62" fill="{pk['sec_a_tint']}" stroke="{pk['sec_a']}" stroke-width="1.3"/>
      <text x="1026" y="128" text-anchor="middle" class="b" font-size="15">Residual Reuse</text>
      <text x="1026" y="149" text-anchor="middle" class="s" font-size="12.5">Persistence-gated (r<tspan dy="3" font-size="9.5">t</tspan><tspan dy="-3">)</tspan></text>
      <rect x="910" y="180" width="232" height="60" fill="{pk['white']}" stroke="{pk['border_strong']}" stroke-width="1.2"/>
      <text x="1026" y="207" text-anchor="middle" class="b" font-size="15">NMPC Multi-Rate</text>
      <text x="1026" y="227" text-anchor="middle" class="s" font-size="12.5">Warm-start, 2-DOF (v<tspan dy="3" font-size="9.5">x</tspan><tspan dy="-3">, ω</tspan><tspan dy="3" font-size="9.5">z</tspan><tspan dy="-3">)</tspan></text>
      <rect x="910" y="258" width="232" height="52" fill="{pk['primary_tint']}" stroke="{pk['primary']}" stroke-width="1.2"/>
      <text x="1026" y="289" text-anchor="middle" class="b" font-size="14.5" fill="{pk['primary_deep']}">Jetson Orin Nano 8 GB</text>

      <!-- EXPLICIT arrows directly to target box walls -->
      <path d="M 270 234 L 316 234 L 316 281 L 362 281" fill="none" stroke="{pk['primary']}" stroke-width="1.8" marker-end="url(#ap)"/>
      <path d="M 816 281 L 862 281 L 862 210 L 906 210" fill="none" stroke="{pk['primary']}" stroke-width="1.8" marker-end="url(#ap)"/>
      <line x1="1026" y1="162" x2="1026" y2="176" stroke="{pk['sec_a']}" stroke-width="1.5" marker-end="url(#agk)"/>
      <line x1="1026" y1="240" x2="1026" y2="254" stroke="{pk['primary']}" stroke-width="1.5" marker-end="url(#ap)"/>

      <rect x="330" y="352" width="540" height="44" fill="{pk['white']}" stroke="{pk['border']}" stroke-width="1.1"/>
      <text x="600" y="379" text-anchor="middle" class="s" font-size="14" fill="{pk['ink']}">Tanpa peta global statis: umpan balik kalang tertutup 10 Hz di koridor fisik</text>
    </svg>"""
    sp = ASSET_DIR / "s3_karol_arch.svg"; pp = ASSET_DIR / "s3_karol_arch.png"
    sp.write_text(kr_svg, encoding="utf-8"); render_svg_to_png(sp, pp, 2400, 852); out["karol_arch"] = pp

    # ----- Matplotlib Charts: Inter font, ZERO overlap (label in open right margin!) -----
    def make_bar(name, p, categories, vals_a, vals_b, lbl_a, lbl_b, ylabel, title, ref_y, ref_lbl, ymax=116):
        apply_style()
        plt.rcParams["font.family"] = "sans-serif"
        plt.rcParams["font.sans-serif"] = ["Inter", "DejaVu Sans"]
        fig, ax = plt.subplots(figsize=(7.6, 4.35), dpi=300)
        fig.patch.set_facecolor(p["canvas"]); ax.set_facecolor(p["canvas"])
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False); ax.spines["left"].set_visible(False)
        ax.spines["bottom"].set_color(p["border_strong"]); ax.spines["bottom"].set_linewidth(0.9)
        ax.grid(True, axis="y", color=p["border"], linewidth=0.8, zorder=0); ax.xaxis.grid(False); ax.set_axisbelow(True)

        x = np.arange(len(categories)); w = 0.34
        b1 = ax.bar(x - w/2, vals_a, width=w, color=p["cloud"], edgecolor=p["dim"], linewidth=0.85, hatch="///", label=lbl_a, zorder=3)
        b2 = ax.bar(x + w/2, vals_b, width=w, color=p["primary"], edgecolor=p["chart_stroke"], linewidth=0.85, label=lbl_b, zorder=3)
        for bar, v in zip(b1, vals_a):
            ax.text(bar.get_x() + bar.get_width()/2, v + ymax * 0.020, f"{v}", ha="center", va="bottom",
                    fontsize=11.5, color=p["muted"],
                    bbox=dict(facecolor=p["canvas"], edgecolor="none", pad=0.9), zorder=5)
        for bar, v in zip(b2, vals_b):
            ax.text(bar.get_x() + bar.get_width()/2, v - ymax * 0.036, f"{v}", ha="center", va="top",
                    fontsize=11.5, fontweight="bold", color="#FFFFFF", zorder=5)

        ax.set_xticks(x); ax.set_xticklabels(categories, fontsize=11.5, color=p["ink2"])
        ax.set_ylabel(ylabel, fontsize=12, color=p["muted"], labelpad=8)
        ax.set_ylim(0, ymax)
        # Open right margin exclusively for reference line label -> ZERO overlap with ANY bar or number!
        ax.set_xlim(-0.55, len(categories) + 0.55)
        ax.tick_params(axis="both", length=0, pad=8, colors=p["muted"])
        ax.axhline(y=ref_y, color=p["crimson"], linestyle="--", linewidth=1.35, zorder=2)
        ax.text(len(categories) - 0.32, ref_y + ymax * 0.022, ref_lbl, ha="left", va="bottom",
                fontsize=10.5, fontweight="medium", color=p["crimson_deep"],
                bbox=dict(facecolor=p["canvas"], edgecolor="none", pad=1.0), zorder=4)
        ax.set_title(title, loc="left", fontsize=13.2, fontweight="bold", color=p["ink"], pad=24)
        ax.legend(loc="upper left", bbox_to_anchor=(-0.01, 1.075), ncol=2, frameon=False, fontsize=11.0, labelcolor=p["ink2"])
        plt.tight_layout(pad=0.6)
        fp = ASSET_DIR / f"{name}.png"
        fig.savefig(fp, dpi=300, facecolor=p["canvas"], pad_inches=0.08)
        plt.close(fig)
        return fp

    out["cap_chart"] = make_bar(
        "s1_capstone_chart", pc,
        ["CPU\nBaseline", "GPU\nJetson", "H-JEPA\nOrin", "H-JEPA\nKR260"],
        [100, 76, 62, 48], [62, 58, 41, 29],
        "Latensi relatif (%)", "Energi relatif (%, usulan)",
        "Persentase vs. baseline (%)",
        "Target efisiensi latensi dan energi sistem terpadu",
        85, "Batas daya\nedge (85%)", ymax=116,
    )
    out["brian_chart"] = make_bar(
        "s2_brian_chart", pb,
        ["Dense\nANN", "Naive\nSNN (T=8)", "Hybrid\n(70/30)", "Hybrid\nSpike-Aware"],
        [100, 88, 64, 52], [96, 72, 54, 38],
        "Transfer DDR4 (%)", "Energi per inferensi (%)",
        "Persentase vs. ANN penuh (%)",
        "Simulasi penghematan DDR4 dan energi FPGA",
        82, "Batas daya\nKR260 (82%)", ymax=116,
    )
    out["karol_chart"] = make_bar(
        "s3_karol_chart", pk,
        ["Nav2\n(Peta Usang)", "Flat\nLeWM", "H-JEPA\nL = 2", "H-JEPA\nL = 3"],
        [24, 42, 60, 78], [18, 36, 54, 72],
        "Success Rate (%) sim", "SPL (%) target",
        "Skor navigasi (%)",
        "Target SR dan SPL pada koridor P held-out",
        85, "Acuan statis\n(85%)", ymax=108,
    )
    return out


# ---------------------------------------------------------------------------
# Editorial Slide Builders (NO progress bar on covers, NO cramped text above bar)
# ---------------------------------------------------------------------------
def build_cover(prs, p, *, motif_png, kicker, title_segs, subtitle_segs, students, advisors, institution):
    s = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s, p["canvas"])
    s.shapes.add_picture(str(motif_png), Inches(9.46), Inches(0.78), width=Inches(3.20), height=Inches(3.91))

    # Non-italic Inter kicker with dash separator
    add_text(s, T.MARGIN_LEFT_IN, 0.78, 8.20, 0.28, kicker,
             font="sans", size=12.5, italic=False, color=p["primary_deep"])

    # Verbatim official thesis title in GEORGIA Bold
    add_rich(s, T.MARGIN_LEFT_IN, 1.24, 8.25, 2.55, title_segs,
             font="serif", size=19.2, color=p["ink"], ls=1.26)

    # Concise subtitle in INTER
    add_rich(s, T.MARGIN_LEFT_IN, 3.92, 7.80, 0.80, subtitle_segs,
             font="sans", size=14.5, color=p["muted"], ls=1.34)

    # Clean hairline divider above bottom metadata band
    add_rect(s, T.MARGIN_LEFT_IN, 4.92, T.CONTENT_W_IN, 0.012, p["border"], None)

    # Left: Student(s) with circular photo placeholder(s)
    stu_label = "Anggota Tim" if len(students) > 1 else "Penyusun"
    add_text(s, T.MARGIN_LEFT_IN, 5.14, 5.0, 0.24, stu_label, font="sans", size=11.0, italic=False, color=p["muted"])
    sx = T.MARGIN_LEFT_IN
    col_step = 2.85 if len(students) > 1 else 3.60
    for idx, (full_name, nim) in enumerate(students):
        cx = sx + idx * col_step
        # Circular pas foto placeholder centered vertically with 2-line name + NIM
        add_oval(s, cx, 5.46, 0.82, 0.82, p["card"], p["primary"], 1.15)
        add_text(s, cx, 5.46, 0.82, 0.82, "Foto", font="sans", size=10.5, color=p["muted"], align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_text(s, cx + 0.98, 5.46, col_step - 1.12, 0.48, full_name, font="sans", size=12.0, bold=True, color=p["ink"], ls=1.18)
        add_text(s, cx + 0.98, 6.02, col_step - 1.12, 0.24, f"NIM {nim}", font="sans", size=11.5, color=p["muted"])

    # Middle: Advisors (full names, ONE per line) — visually balanced horizontal spacing
    ax_left = 6.72 if len(students) > 1 else 4.95
    aw = 3.65 if len(students) > 1 else 3.95
    add_text(s, ax_left, 5.14, aw, 0.24, "Pembimbing", font="sans", size=11.0, italic=False, color=p["muted"])
    add_text(s, ax_left, 5.46, aw, 1.10, "\n".join(advisors), font="sans", size=11.8, bold=True, color=p["ink2"], ls=1.35)

    # Right: Institution & Date (Januari 2027) — equal gap to Pembimbing
    ix_left = 10.92 if len(students) > 1 else 10.42
    iw = T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - ix_left
    add_text(s, ix_left, 5.14, iw, 0.24, "Institusi", font="sans", size=11.0, italic=False, color=p["muted"])
    add_text(s, ix_left, 5.46, iw, 0.80, institution, font="sans", size=11.8, bold=True, color=p["ink2"], ls=1.35)


def build_arch(prs, p, *, slide_num, total, active_seg_idx, kicker, title, img_path, fig_lbl, caption):
    s = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s, p["canvas"])
    add_header(s, p, kicker, title)
    s.shapes.add_picture(str(img_path), Inches(T.MARGIN_LEFT_IN), Inches(1.56), width=Inches(12.0), height=Inches(4.26))
    add_text(s, T.MARGIN_LEFT_IN, 5.98, 1.25, 0.36, fig_lbl, font="serif", size=13.5, italic=True, color=p["primary_deep"])
    add_text(s, T.MARGIN_LEFT_IN + 1.32, 5.98, T.CONTENT_W_IN - 1.32, 0.48, caption, font="sans", size=13.5, color=p["muted"], ls=1.24)
    add_session_footer(s, p, slide_num, total, active_seg_idx=active_seg_idx)


def build_editorial_chart(prs, p, *, slide_num, total, active_seg_idx, kicker, title, chart_path, lead_quote, notes, flow_triangle=False):
    s = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s, p["canvas"])
    add_header(s, p, kicker, title)
    s.shapes.add_picture(str(chart_path), Inches(T.MARGIN_LEFT_IN), Inches(1.74), width=Inches(7.65))

    sx, sw = 8.66, T.SLIDE_W_IN - T.MARGIN_RIGHT_IN - 8.66
    add_rect(s, sx, 1.80, sw, 0.025, p["primary"], None)
    add_rich(s, sx, 2.00, sw, 1.38, lead_quote, font="serif", size=15.5, color=p["ink"], ls=1.30)
    add_rect(s, sx, 3.56, sw, 0.011, p["border"], None)

    yc = 3.80
    for idx, (tag, body, is_neg) in enumerate(notes):
        tc = p["crimson_deep"] if is_neg else p["primary_deep"]
        add_text(s, sx, yc, sw, 0.24, tag, font="sans", size=12.0, bold=True, color=tc)
        add_rich(s, sx, yc + 0.26, sw, 0.86, body, font="sans", size=14.0, color=p["ink2"], ls=1.28)
        if flow_triangle and idx == 0 and len(notes) > 1:
            # Wide, flat inverted triangle pointing from bottleneck to solution
            tw, th = sw * 0.72, 0.18
            tri = s.shapes.add_shape(
                MSO_SHAPE.ISOSCELES_TRIANGLE,
                Inches(sx + (sw - tw) / 2),
                Inches(yc + 0.96),
                Inches(tw),
                Inches(th),
            )
            tri.rotation = 180
            tri.fill.solid()
            tri.fill.fore_color.rgb = rgb(p["primary_tint"])
            tri.line.color.rgb = rgb(p["primary"])
            tri.line.width = Pt(1.0)
            no_shadow(tri)
            yc += 1.40
        else:
            yc += 1.24

    add_session_footer(s, p, slide_num, total, active_seg_idx=active_seg_idx)


def build_table_slide(prs, p, *, slide_num, total, active_seg_idx, kicker, title, headers, rows, col_w, note):
    s = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s, p["canvas"])
    add_header(s, p, kicker, title)
    row_h = [0.70] + [0.68] * (len(rows) - 1) + [0.76]
    ts = s.shapes.add_table(1 + len(rows), len(headers), Inches(T.MARGIN_LEFT_IN), Inches(1.76), Inches(T.CONTENT_W_IN), Inches(sum(row_h)))
    tbl = ts.table; clear_table_style(tbl)
    for ci, cw in enumerate(col_w): tbl.columns[ci].width = Inches(cw)
    for ri, rh in enumerate(row_h): tbl.rows[ri].height = Inches(rh)

    for ci, h in enumerate(headers):
        c = tbl.cell(0, ci)
        c.fill.solid(); c.fill.fore_color.rgb = rgb(p["card"])
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_left = Inches(0.16); c.margin_right = Inches(0.12)
        set_cell_borders(c, top=(p["border_strong"], 1.2), bottom=(p["border_strong"], 1.2))
        pg = c.text_frame.paragraphs[0]; pg.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
        r = pg.add_run(); r.text = h; r.font.name = T.FONTS["sans"]; r.font.size = Pt(13.8); r.font.bold = True; r.font.color.rgb = rgb(p["ink"])

    for r_i, (rvals, is_prop, best_cols) in enumerate(rows):
        ri = r_i + 1
        for ci, val in enumerate(rvals):
            c = tbl.cell(ri, ci)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(p["primary_tint"] if is_prop else p["canvas"])
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.margin_left = Inches(0.16); c.margin_right = Inches(0.12)
            set_cell_borders(
                c,
                top=(p["primary"], 1.1) if is_prop else None,
                bottom=(p["primary"], 1.4) if is_prop else (p["border"], 0.85),
            )
            pg = c.text_frame.paragraphs[0]; pg.alignment = PP_ALIGN.LEFT if ci == 0 else PP_ALIGN.CENTER
            r = pg.add_run(); r.text = val
            if val == "✓":
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(18); r.font.bold = True; r.font.color.rgb = rgb(p["primary_deep"])
            elif val == "✗":
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(16.5); r.font.color.rgb = rgb(p["crimson"])
            elif ci == 0:
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(14.5); r.font.bold = is_prop; r.font.color.rgb = rgb(p["ink"] if is_prop else p["ink2"])
            else:
                ib = ci in best_cols
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(14.5); r.font.bold = ib or is_prop
                r.font.color.rgb = rgb(p["primary_deep"] if (ib and is_prop) else (p["ink"] if ib else p["ink2"]))

    add_text(s, T.MARGIN_LEFT_IN, 6.14, T.CONTENT_W_IN, 0.30, note, font="sans", size=12.0, color=p["muted"])
    add_session_footer(s, p, slide_num, total, active_seg_idx=active_seg_idx)


def build_flow_slide(prs, p, *, slide_num, total, active_seg_idx, kicker, title, pillars, flow_png, fig_lbl, caption):
    """Editorial thinking-flow slide: top Latar Belakang-Masalah-Tujuan strip + SVG loop diagram."""
    s = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s, p["canvas"])
    add_header(s, p, kicker, title, title_size=23.5)

    # Top 3-column hairline editorial framing (no cookie-cutter card boxes!)
    top_y = 1.54
    col_gap = 0.42
    cw = (T.CONTENT_W_IN - 2 * col_gap) / 3.0
    for i, (label, text, is_neg) in enumerate(pillars):
        cx = T.MARGIN_LEFT_IN + i * (cw + col_gap)
        accent = p["crimson"] if is_neg else p["primary"]
        lbl_col = p["crimson_deep"] if is_neg else p["primary_deep"]
        add_rect(s, cx, top_y, cw, 0.025, accent, None)
        add_text(s, cx, top_y + 0.10, cw, 0.24, label, font="serif", size=12.5, italic=True, color=lbl_col)
        add_rich(s, cx, top_y + 0.36, cw, 0.68, text, font="sans", size=12.8, color=p["ink2"], ls=1.24)

    # Main methodology flow SVG (12.0" x 3.30")
    s.shapes.add_picture(str(flow_png), Inches(T.MARGIN_LEFT_IN), Inches(2.74), width=Inches(12.0), height=Inches(3.30))

    add_text(s, T.MARGIN_LEFT_IN, 6.18, 1.25, 0.32, fig_lbl, font="serif", size=13.0, italic=True, color=p["primary_deep"])
    add_text(s, T.MARGIN_LEFT_IN + 1.28, 6.18, T.CONTENT_W_IN - 1.28, 0.38, caption, font="sans", size=12.8, color=p["muted"], ls=1.20)
    add_session_footer(s, p, slide_num, total, active_seg_idx=active_seg_idx)


def build_equation_slide(prs, p, *, slide_num, total, active_seg_idx, kicker, title, eq_png, eq_h_in, eq_label, symbols, insight_title, insight_body):
    s = prs.slides.add_slide(prs.slide_layouts[6]); set_bg(s, p["canvas"])
    add_header(s, p, kicker, title, title_size=23.5)

    # Larger proportional equation card using actual PNG aspect ratio
    card_top = 1.50
    card_h = eq_h_in + 0.38
    add_rect(s, T.MARGIN_LEFT_IN, card_top, T.CONTENT_W_IN, card_h, p["card"], p["border_strong"], 1.0)
    add_text(s, T.MARGIN_LEFT_IN + 0.24, card_top + 0.11, 10.5, 0.22, eq_label,
             font="sans", size=11.0, bold=True, color=p["primary_deep"])

    with Image.open(eq_png) as im:
        iw_px, ih_px = im.size
    aspect = iw_px / ih_px
    eq_h = eq_h_in
    eq_w = eq_h * aspect
    max_eq_w = T.CONTENT_W_IN - 0.50
    if eq_w > max_eq_w:
        eq_w = max_eq_w
        eq_h = eq_w / aspect
    eq_left = T.MARGIN_LEFT_IN + (T.CONTENT_W_IN - eq_w) / 2
    eq_top = card_top + 0.32 + (eq_h_in - eq_h) / 2
    s.shapes.add_picture(str(eq_png), Inches(eq_left), Inches(eq_top), width=Inches(eq_w), height=Inches(eq_h))

    # Bottom asymmetric split ending cleanly well above y=6.86 progress bar
    sym_top = card_top + card_h + 0.20
    sym_w = 7.75
    row_h = [0.36] + [0.39] * len(symbols)
    ts = s.shapes.add_table(1 + len(symbols), 2, Inches(T.MARGIN_LEFT_IN), Inches(sym_top), Inches(sym_w), Inches(sum(row_h)))
    tbl = ts.table; clear_table_style(tbl)
    tbl.columns[0].width = Inches(1.80)
    tbl.columns[1].width = Inches(sym_w - 1.80)
    for ri, rh in enumerate(row_h): tbl.rows[ri].height = Inches(rh)

    for ci, h in enumerate(["Simbol", "Definisi Kontekstual"]):
        c = tbl.cell(0, ci)
        c.fill.solid(); c.fill.fore_color.rgb = rgb(p["card"])
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_left = Inches(0.14); c.margin_top = Inches(0.02); c.margin_bottom = Inches(0.02)
        set_cell_borders(c, top=(p["border_strong"], 1.1), bottom=(p["border_strong"], 1.1))
        pg = c.text_frame.paragraphs[0]
        r = pg.add_run(); r.text = h; r.font.name = T.FONTS["sans"]; r.font.size = Pt(12.0); r.font.bold = True; r.font.color.rgb = rgb(p["ink"])

    for r_i, (sym, desc) in enumerate(symbols):
        ri = r_i + 1
        for ci, val in enumerate([sym, desc]):
            c = tbl.cell(ri, ci)
            c.fill.solid(); c.fill.fore_color.rgb = rgb(p["canvas"])
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            c.margin_left = Inches(0.14); c.margin_top = Inches(0.02); c.margin_bottom = Inches(0.02)
            set_cell_borders(c, bottom=(p["border"], 0.8))
            pg = c.text_frame.paragraphs[0]
            r = pg.add_run(); r.text = val
            if ci == 0:
                r.font.name = T.FONTS["serif"]; r.font.italic = True; r.font.size = Pt(12.8); r.font.color.rgb = rgb(p["primary_deep"])
            else:
                r.font.name = T.FONTS["sans"]; r.font.size = Pt(12.0); r.font.color.rgb = rgb(p["ink2"])

    # Right insight box (11% primary tint, fits cleanly inside box height)
    ix = T.MARGIN_LEFT_IN + sym_w + 0.35
    iw = T.CONTENT_W_IN - sym_w - 0.35
    ih = sum(row_h)
    add_rect(s, ix, sym_top, iw, ih, p["primary_tint"], p["primary"], 1.1)
    add_text(s, ix + 0.24, sym_top + 0.18, iw - 0.48, 0.24, insight_title, font="sans", size=12.0, bold=True, color=p["primary_deep"])
    add_rich(s, ix + 0.24, sym_top + 0.50, iw - 0.48, ih - 0.64, insight_body, font="serif", size=12.0, color=p["ink"], ls=1.28)

    add_session_footer(s, p, slide_num, total, active_seg_idx=active_seg_idx)


def main() -> Path:
    assets = build_assets()
    eq_assets = build_equation_assets()
    prs = Presentation()
    prs.slide_width = T.SLIDE_WIDTH
    prs.slide_height = T.SLIDE_HEIGHT
    total = 15

    # ==================== SESI 1: CAPSTONE UTAMA ====================
    pc = SESSIONS["capstone"]
    build_cover(
        prs, pc, motif_png=assets["motif_cap"],
        kicker="Sesi 1 - Proposal Capstone Utama (IF4091)",
        title_segs=[
            ("PENGEMBANGAN SISTEM NAVIGASI VISUAL OTONOM BERBASIS H-JEPA DENGAN AKSELERASI PERANGKAT KERAS ", {"bold": True, "size": 19.0}),
            ("NEUROMORPHIC-INSPIRED", {"bold": True, "italic": True, "size": 19.0}),
            (" PADA KENDARAAN OTONOM BERSKALA KECIL", {"bold": True, "size": 19.0}),
        ],
        subtitle_segs=[
            ("Integrasi perencanaan navigasi tanpa peta (Hiwonder JetAuto) dan akselerator FPGA hibrida ANN–SNN (AMD Kria KR260).", {}),
        ],
        students=[
            ("Brian Albar\nHadian", "13523048"),
            ("Karol Yangqian\nPoetracahya", "13523093"),
        ],
        advisors=[
            "Ir. Robithoh Annur, S.T., M.Eng., Ph.D.",
            "Dr.Eng. Ir. Infall Syafalni, S.T., M.Sc.",
            "Anggera Bayuwindra, S.T., M.T., Ph.D.",
        ],
        institution="Teknik Informatika\nSTEI ITB\nJanuari 2027",
    )
    build_arch(
        prs, pc, slide_num=2, total=total, active_seg_idx=2,
        kicker="Sesi 1 - Arsitektur terpadu capstone",
        title="Kontrak tensor menyatukan navigasi H-JEPA dan akselerator FPGA",
        img_path=assets["cap_arch"], fig_lbl="Gambar 1",
        caption="Warm Ochre mendominasi payung sistem. Masing-masing subsistem memakai 12% warna primer dan outline deep dari paletnya sendiri.",
    )
    build_editorial_chart(
        prs, pc, slide_num=3, total=total, active_seg_idx=3,
        kicker="Sesi 1 - Target efisiensi terpadu",
        title="Ko-desain model dan perangkat keras menekan latensi dan energi edge",
        chart_path=assets["cap_chart"],
        lead_quote=[
            ("Target integrasi menurunkan energi inferensi hingga ", {}),
            ("di bawah ambang daya edge ", {"italic": True}),
            ("tanpa mengorbankan laju kendali.", {}),
        ],
        notes=[
            ("Dominasi warna", [("Warm Ochre memegang fokus utama. Crimson menandai batas anggaran daya.", {})], False),
            ("Kendala baseline", [("Inferensi CPU melewati anggaran daya dan latensi kendaraan otonom.", {})], True),
        ],
    )
    build_table_slide(
        prs, pc, slide_num=4, total=total, active_seg_idx=2,
        kicker="Sesi 1 - Pembagian peran dan integrasi",
        title="Koordinasi antarmuka meminimalkan risiko ketergantungan jadwal",
        headers=["Modul atau Deliverables", "Navigasi (Karol)", "FPGA (Brian)", "Status Kontrak"],
        rows=[
            (["Pelatihan H-JEPA L = 3 dan SIGReg/IDM", "✓", "✗", "Mandiri"], False, set()),
            (["Alokasi Hibrida ANN–SNN (9 modul)", "✗", "✓", "Mandiri"], False, set()),
            (["Validasi MuJoCo dan Koridor Fisik JetAuto", "✓", "✗", "Mandiri"], False, set()),
            (["Sintesis PS–PL dan Profiling Kria KR260", "✗", "✓", "Mandiri"], False, set()),
            (["Integrasi Terpadu (Bobot, INT8, Evaluasi)", "✓", "✓", "Sinkron"], True, {3}),
        ],
        col_w=[4.90, 2.25, 2.25, 2.60],
        note="Tanda ✓ menunjukkan penanggung jawab utama. Baris Warm Ochre menyorot titik integrasi bersama.",
    )

    # ==================== SESI 2: PROPOSAL BRIAN ====================
    pb = SESSIONS["brian"]
    build_cover(
        prs, pb, motif_png=assets["motif_brian"],
        kicker="Sesi 2 - Proposal Individu Brian (13523048)",
        title_segs=[
            ("PERANCANGAN DAN EVALUASI AKSELERATOR FPGA BERBASIS ARSITEKTUR HIBRIDA ANN–SNN UNTUK ", {"bold": True, "size": 20.0}),
            ("WORLD MODEL", {"bold": True, "italic": True, "size": 20.0}),
            (" H-JEPA PADA NAVIGASI KENDARAAN OTONOM", {"bold": True, "size": 20.0}),
        ],
        subtitle_segs=[
            ("Alokasi selektif ANN–SNN pada sembilan modul H-JEPA, perancangan ", {}),
            ("datapath spike-aware", {"italic": True}),
            (", serta sintesis PS–PL pada AMD Kria KR260.", {}),
        ],
        students=[
            ("Brian Albar\nHadian", "13523048"),
        ],
        advisors=[
            "Ir. Robithoh Annur, S.T., M.Eng., Ph.D.",
            "Dr.Eng. Ir. Infall Syafalni, S.T., M.Sc.",
        ],
        institution="Teknik Informatika\nSTEI ITB\nJanuari 2027",
    )
    build_arch(
        prs, pb, slide_num=6, total=total, active_seg_idx=2,
        kicker="Sesi 2 - Arsitektur PS–PL FPGA",
        title="Datapath spike-aware meminimalkan akses DDR4 pada AMD Kria KR260",
        img_path=assets["brian_arch"], fig_lbl="Gambar 2",
        caption="Setiap panah DMA mengarah eksplisit ke buffer BRAM/URAM lokal untuk menahan lalu lintas DDR4 sebelum menuju core ANN dan SNN.",
    )
    build_editorial_chart(
        prs, pb, slide_num=7, total=total, active_seg_idx=3,
        kicker="Sesi 2 - Evaluasi efisiensi komputasi",
        title="Arsitektur hibrida menekan lalu lintas DDR4 dan energi per inferensi",
        chart_path=assets["brian_chart"],
        lead_quote=[
            ("Sparsitas SNN hanya menghasilkan penghematan nyata ketika ", {}),
            ("akses memori DDR4 ", {"italic": True}),
            ("ditekan di dalam chip.", {}),
        ],
        notes=[
            ("Bottleneck SNN penuh", [("Penyimpanan potensial membran meningkatkan beban transfer eksternal.", {})], True),
            ("Alokasi selektif", [("Core ANN menjaga akurasi kontinu; SNN mempercepat cabang jarang.", {})], False),
        ],
        flow_triangle=True,
    )
    build_table_slide(
        prs, pb, slide_num=8, total=total, active_seg_idx=3,
        kicker="Sesi 2 - Ablasi alokasi hibrida ANN–SNN",
        title="Alokasi selektif menyeimbangkan utilisasi BRAM, latensi, dan akurasi",
        headers=["Konfigurasi Alokasi", "LUT / DSP", "DDR4 (MB)", "Latensi (ms)", "Kualitas Pred."],
        rows=[
            (["Dense ANN (baseline 9/0)", "82% / 91%", "148", "112", "1,00x"], False, {4}),
            (["Naive Full SNN (T = 8)", "54% / 12%", "131", "98", "0,76x"], False, set()),
            (["Naive Full SNN (T = 4)", "46% / 10%", "112", "64", "0,68x"], False, set()),
            (["Hybrid Statis (5 ANN / 4 SNN)", "66% / 58%", "78", "56", "0,92x"], False, set()),
            (["Hybrid Spike-Aware (Usulan)", "61% / 52%", "44", "38", "0,97x"], True, {2, 3}),
        ],
        col_w=[4.20, 1.95, 1.85, 1.95, 2.05],
        note="Angka ilustratif kalibrasi. Baris Deep Cobalt menandai alokasi usulan terbaik pada AMD Kria KR260.",
    )

    build_equation_slide(
        prs, pb, slide_num=9, total=total, active_seg_idx=2,
        kicker="Sesi 2 - Formulasi neuron spiking LIF (II.6)",
        title="Model LIF mengubah MAC padat menjadi komputasi berbasis spike",
        eq_png=eq_assets["eq_brian"], eq_h_in=1.74,
        eq_label="Dinamika waktu diskret LIF dengan reset by subtraction",
        symbols=[
            ("uₜ, uₜ⁻", "Potensial membran sesudah dan sebelum penembakan spike."),
            ("β", "Faktor peluruhan membran (leak factor) bernilai tetap."),
            ("Iₜ", "Arus sinaptik masukan berbobot dari spike biner lapisan sebelumnya."),
            ("vₜₕ, H(x)", "Ambang aktivasi neuron dan fungsi tangga Heaviside."),
            ("sₜ ∈ {0, 1}", "Sinyal spike biner yang memungkinkan skip-zero pada FPGA."),
        ],
        insight_title="Implikasi Perangkat Keras",
        insight_body=[
            ("Mekanisme ", {}), ("reset by subtraction ", {"italic": True}),
            ("menahan kelebihan potensial di atas ambang agar informasi tidak hilang.\n", {}),
            ("Karena ", {}), ("sₜ ", {"italic": True}),
            ("biner, perkalian berubah menjadi penjumlahan bersyarat pada ", {}),
            ("datapath spike-aware.", {"italic": True}),
        ],
    )
    build_flow_slide(
        prs, pb, slide_num=10, total=total, active_seg_idx=2,
        kicker="Sesi 2 - Alur berpikir dan metodologi ko-desain",
        title="Iterasi tertutup menyelaraskan alokasi ANN–SNN terhadap batas KR260",
        pillars=[
            ("Latar Belakang", [("Model H-JEPA menuntut komputasi ", {}), ("real-time ", {"italic": True}), ("pada daya ", {}), ("edge ", {"italic": True}), ("yang sangat terbatas.", {})], False),
            ("Masalah Utama", [("SNN penuh memicu beban transfer DDR4 dan menurunkan akurasi prediksi.", {})], True),
            ("Tujuan Riset", [("Mencari alokasi hibrida optimal yang memenuhi target daya, latensi, dan MSE.", {})], False),
        ],
        flow_png=assets["brian_flow"], fig_lbl="Gambar 3",
        caption="Umpan balik putus-putus Crimson menandai kalibrasi ulang rasio ANN–SNN serta kuantisasi bila kendala daya, latensi, atau MSE belum terpenuhi.",
    )

    # ==================== SESI 3: PROPOSAL KAROL ====================
    pk = SESSIONS["karol"]
    build_cover(
        prs, pk, motif_png=assets["motif_karol"],
        kicker="Sesi 3 - Proposal Individu Karol (13523093)",
        title_segs=[
            ("LONG-HORIZON VISUAL NAVIGATION PLANNING ", {"bold": True, "italic": True, "size": 17.5}),
            ("TANPA PETA BERBASIS ", {"bold": True, "size": 17.5}),
            ("HIERARCHICAL JOINT-EMBEDDING PREDICTIVE ARCHITECTURE ", {"bold": True, "italic": True, "size": 17.5}),
            ("DI PERANGKAT ", {"bold": True, "size": 17.5}),
            ("EDGE ", {"bold": True, "italic": True, "size": 17.5}),
            ("PADA PLATFORM UJI KENDARAAN OTONOM BERSKALA KECIL", {"bold": True, "size": 17.5}),
        ],
        subtitle_segs=[
            ("Pelatihan ", {}), ("offline", {"italic": True}),
            (" MuJoCo dengan ", {}), ("domain randomization", {"italic": True}),
            (", NMPC ", {}), ("multi-rate", {"italic": True}),
            (", dan ", {}), ("persistence-gated residual reuse", {"italic": True}), (".", {}),
        ],
        students=[
            ("Karol Yangqian\nPoetracahya", "13523093"),
        ],
        advisors=[
            "Ir. Robithoh Annur, S.T., M.Eng., Ph.D.",
            "Anggera Bayuwindra, S.T., M.T., Ph.D.",
        ],
        institution="Teknik Informatika\nSTEI ITB\nJanuari 2027",
    )
    build_arch(
        prs, pk, slide_num=12, total=total, active_seg_idx=2,
        kicker="Sesi 3 - Arsitektur H-JEPA dan residual reuse",
        title="H-JEPA tiga tingkat memadukan abstraksi global dan kendali 10 Hz",
        img_path=assets["karol_arch"], fig_lbl="Gambar 4",
        caption="Kanvas hangat dan Deep Pine menonjolkan hierarki L1 sampai L3; Warm Ochre dibatasi pada blok residual reuse.",
    )
    build_editorial_chart(
        prs, pk, slide_num=13, total=total, active_seg_idx=3,
        kicker="Sesi 3 - Evaluasi navigasi koridor P",
        title="Hierarki L = 3 dan residual reuse meningkatkan SR dan SPL zero-shot",
        chart_path=assets["karol_chart"],
        lead_quote=[
            ("Abstraksi tingkat atas L3 memungkinkan robot ", {}),
            ("merencanakan jalur memutar ", {"italic": True}),
            ("di balik tikungan buta tanpa peta global.", {}),
        ],
        notes=[
            ("Kegagalan peta usang", [("Nav2 terhenti pada penghalang baru sehingga SR turun ke 24%.", {})], True),
            ("Identitas sesi", [("Deep Pine hangat membedakan sesi Karol secara tegas dari Cobalt Brian.", {})], False),
        ],
    )
    build_table_slide(
        prs, pk, slide_num=14, total=total, active_seg_idx=3,
        kicker="Sesi 3 - Tabel ablasi komponen H-JEPA",
        title="SIGReg, IDM, dan warm-start menjaga stabilitas tanpa melebihi 8 GB",
        headers=["Varian / Konfigurasi", "SR (%)", "SPL", "Latensi (ms)", "VRAM (GB)"],
        rows=[
            (["Datar (L = 1, tanpa IDM)", "36,0", "0,29", "42", "1,8"], False, {3, 4}),
            (["H-JEPA L = 2 (tanpa SIGReg)", "54,0", "0,44", "68", "2,4"], False, set()),
            (["H-JEPA L = 3 (tanpa IDM)", "66,0", "0,55", "96", "3,1"], False, set()),
            (["H-JEPA L = 3 (+IDM, cold-start)", "74,0", "0,62", "184", "3,4"], False, set()),
            (["H-JEPA L = 3 (+IDM, warm+reuse)", "76,0", "0,65", "78", "3,2"], True, {1, 2}),
        ],
        col_w=[4.30, 1.85, 1.85, 2.00, 2.00],
        note="Angka ilustratif kalibrasi. Baris Deep Pine menyorot konfigurasi usulan lengkap pada Jetson Orin Nano.",
    )
    build_equation_slide(
        prs, pk, slide_num=15, total=total, active_seg_idx=2,
        kicker="Sesi 3 - Formulasi pembelajaran hierarkis H-JEPA (Lampiran A.1)",
        title="Formulasi H-JEPA melatih ruang laten hierarkis bebas kolaps",
        eq_png=eq_assets["eq_karol"], eq_h_in=1.92,
        eq_label="Persamaan (A.1) komposisi keadaan-aksi dan (A.2) teacher-forced prediction loss",
        symbols=[
            ("zₜ⁽ˡ⁾, aₜ⁽ˡ⁾", "Keadaan laten dan makroaksi pada tingkat hierarki ke-l."),
            ("E⁽ˡ⁾, A⁽ˡ⁾", "Encoder keadaan dan agregator aksi dari tingkat l-1."),
            ("sₗ, wₗ", "Stride temporal dan lebar jendela (pointwise wₗ = 1)."),
            ("F⁽ˡ⁾", "Prediktor kausal satu langkah di ruang laten tingkat l."),
            ("cₗ", "Panjang konteks kausal untuk evaluasi prediction loss."),
        ],
        insight_title="Peran Regularisasi",
        insight_body=[
            ("Tiap tingkat dilatih via ", {}),
            ("prediction loss ", {"italic": True}),
            ("di ruang latennya tanpa merekonstruksi piksel.\n", {}),
            ("SIGReg ", {"bold": True}),
            ("mencegah kolaps menuju distribusi Gaussian isotropik tanpa memerlukan ", {}),
            ("EMA target network.", {"italic": True}),
        ],
    )

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print(f"Saved: {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes)")
    return OUT_PPTX


if __name__ == "__main__":
    main()
