#!/usr/bin/env python3
"""
Build Proposal_Capstone_Utama.docx from the modular LaTeX sources so it matches
main.pdf accurately (A4 portrait, 3.17cm L/R & 2.54cm T/B margins, 12pt Times
New Roman, 1.5 spacing, exact frontmatter, BAB I-IV + Daftar Pustaka + Lampiran A,
native Word OMML equations, 4-sided bordered fixed-width tables, and 300 DPI TikZ diagrams).
"""

import os
import re
import struct
import subprocess
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

REPO = "/home/brian-hadian/vs-code-data/Tugas-Akhir-Capstone"
WORK = "/tmp/capstone_docx_build"
IMG_DIR = os.path.join(REPO, "figures", "rendered")
os.makedirs(WORK, exist_ok=True)
os.makedirs(IMG_DIR, exist_ok=True)

# 1. Compile main TeX twice to harvest exact .toc, .lof, .lot, .aux labels
MAIN_TEX = "13523048_13523093_Proposal_Capstone_Utama.tex"
subprocess.run(["pdflatex", "-interaction=nonstopmode", MAIN_TEX], cwd=REPO,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run(["pdflatex", "-interaction=nonstopmode", MAIN_TEX], cwd=REPO,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# Harvest label->number and label->page from all .aux files in root & chapters/
label_map, pageref_map = {}, {}
for root_d, _, files in os.walk(REPO):
    rel = os.path.relpath(root_d, REPO)
    if rel.startswith(("Tugas-Akhir", "tugas_akhir", ".git")):
        continue
    for fn in files:
        if fn.endswith(".aux"):
            with open(os.path.join(root_d, fn), encoding="utf-8", errors="ignore") as f:
                for line in f:
                    m = re.match(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}", line)
                    if m:
                        label_map[m.group(1)] = m.group(2)
                        pageref_map[m.group(1)] = m.group(3)

def clean_tex_str(s):
    s = re.sub(r"\\numberline\s*\{([^}]*)\}", r"\1 ", s)
    s = re.sub(r"\\textit\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\emph\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\textbf\{([^}]*)\}", r"\1", s)
    s = re.sub(r"\\texttt\{([^}]*)\}", r"\1", s)
    s = s.replace("\\&", "&").replace("~", " ").replace("--", "-")
    s = re.sub(r"\$([^$]+)\$", r"\1", s)
    s = re.sub(r"[{}]", "", s)
    return re.sub(r"\s+", " ", s).strip()

def parse_toc_file(path):
    entries = []
    if not os.path.exists(path):
        return entries
    with open(path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = re.match(r"\\contentsline\s*\{([^}]+)\}\{(.*)\}\{([^}]*)\}\{[^}]*\}", line.strip())
            if m:
                entries.append((m.group(1), clean_tex_str(m.group(2)), m.group(3)))
    return entries

toc_entries = parse_toc_file(os.path.join(REPO, "main.toc"))
lof_entries = parse_toc_file(os.path.join(REPO, "main.lof"))
lot_entries = parse_toc_file(os.path.join(REPO, "main.lot"))

# Clean build aux files in repo
for root_d, _, files in os.walk(REPO):
    rel = os.path.relpath(root_d, REPO)
    if rel.startswith(("Tugas-Akhir", "tugas_akhir", ".git")):
        continue
    for fn in files:
        if fn.endswith((".aux", ".log", ".out", ".toc", ".lof", ".lot")):
            try:
                os.remove(os.path.join(root_d, fn))
            except OSError:
                pass

# 2. Preprocess modular chapters for Pandoc (preserving OMML math, exact headings, captions, figures)
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV"}

def preprocess_chapter(txt, chap_num=None):
    sec_n, sub_n = 0, 0

    def rep_chapter(m):
        title = m.group(1)
        pb = "" if chap_num == 1 else "\n\n@@PAGEBREAK@@\n\n"
        if chap_num:
            return f"{pb}\\chapter*{{BAB {ROMAN[chap_num]} :: {title}}}\n\n"
        return f"{pb}\\chapter*{{{title}}}\n\n"

    def rep_sec(m):
        nonlocal sec_n, sub_n
        sec_n += 1
        sub_n = 0
        if chap_num:
            return f"\\section*{{{ROMAN[chap_num]}.{sec_n} {m.group(1)}}}"
        return f"\\section*{{{m.group(1)}}}"

    def rep_sub(m):
        nonlocal sub_n
        sub_n += 1
        if chap_num:
            return f"\\subsection*{{{ROMAN[chap_num]}.{sec_n}.{sub_n} {m.group(1)}}}"
        return f"\\subsection*{{{m.group(1)}}}"

    txt = re.sub(r"\\setlength\{[^}]+\}\{[^}]+\}", "", txt)
    txt = re.sub(r"\\renewcommand\{\\arraystretch\}\{[^}]+\}", "", txt)
    txt = re.sub(r"\\renewcommand\{\\thetable\}\{(?:[^{}]|\{[^{}]*\})*\}", "", txt)
    txt = re.sub(r"\\renewcommand\{\\thefigure\}\{(?:[^{}]|\{[^{}]*\})*\}", "", txt)
    txt = re.sub(r"\\setcounter\{[^}]+\}\{[^}]+\}", "", txt)
    txt = txt.replace("\\phantomsection", "")
    txt = re.sub(r"\\addcontentsline\{[^}]+\}\{[^}]+\}\{(?:[^{}]|\{[^{}]*\})*\}", "", txt)
    txt = re.sub(r"\\vspace\*?\{[^}]+\}", "", txt)
    txt = re.sub(r"L\{([^}]+)\}", r"p{\1}", txt)
    txt = re.sub(r"C\{([^}]+)\}", r"p{\1}", txt)
    txt = txt.replace("\\singlespacing", "").replace("\\onehalfspacing", "")
    txt = txt.replace("\\appendix", "")

    # Resolve cross-references
    txt = re.sub(r"\\eqref\{([^}]+)\}", lambda m: "(" + label_map.get(m.group(1), "?") + ")", txt)
    txt = re.sub(r"\\ref\{([^}]+)\}", lambda m: label_map.get(m.group(1), "?"), txt)
    txt = re.sub(r"\\pageref\{([^}]+)\}", lambda m: pageref_map.get(m.group(1), "?"), txt)

    txt = txt.replace("\\clearpage", "\n\n@@PAGEBREAK@@\n\n")
    txt = txt.replace("\\pagebreak", "")

    txt = re.sub(r"\\chapter\{([^}]+)\}", rep_chapter, txt)
    txt = re.sub(r"\\chapter\*\{([^}]+)\}", lambda m: f"\n\n@@PAGEBREAK@@\n\n\\chapter*{{{m.group(1)}}}\n\n", txt)
    txt = re.sub(r"\\section\{([^}]+)\}", rep_sec, txt)
    txt = re.sub(r"\\subsection\{([^}]+)\}", rep_sub, txt)

    # Normalize optional caption args
    txt = re.sub(r"\\caption(\[[^\]]*\])?\{", lambda m: "\\caption{", txt)

    # Convert figures/rendered/*.pdf -> token without underscores for pandoc
    txt = re.sub(
        r"\\includegraphics\[[^\]]*\]\{figures/rendered/([A-Za-z0-9_]+)\.pdf\}",
        lambda m: f"@@IMG:{m.group(1).replace('_', '-')}@@",
        txt,
    )

    def unwrap_fig(m):
        body = m.group(1)
        cap_m = re.search(r"\\caption\{((?:[^{}]|\{[^{}]*\})*)\}", body)
        lbl_m = re.search(r"\\label\{([^}]+)\}", body)
        img_m = re.search(r"@@IMG:[^@]+@@", body)
        num = label_map.get(lbl_m.group(1), "") if lbl_m else ""
        cap_txt = cap_m.group(1) if cap_m else ""
        img_tok = img_m.group(0) if img_m else ""
        prefix = f"Gambar {num}: " if num else "Gambar: "
        return f"\n\n{img_tok}\n\n@@FIGCAP@@{prefix}{cap_txt}\n\n"
    txt = re.sub(r"\\begin\{figure\}(?:\[[^\]]*\])?(.*?)\\end\{figure\}", unwrap_fig, txt, flags=re.S)

    def prefix_table_cap(m):
        body = m.group(1)
        lbl_m = re.search(r"\\label\{([^}]+)\}", body)
        num = label_map.get(lbl_m.group(1), "") if lbl_m else ""
        cap_m = re.search(r"\\caption\{((?:[^{}]|\{[^{}]*\})*)\}", body)
        if cap_m:
            cap_txt = cap_m.group(1)
            body = body.replace(cap_m.group(0), "")
            prefix = f"Tabel {num}: " if num else "Tabel: "
            return f"\n\n@@TABCAP@@{prefix}{cap_txt}\n\n\\begin{{table}}[H]{body}\\end{{table}}\n\n"
        return m.group(0)
    txt = re.sub(r"\\begin\{table\}(?:\[[^\]]*\])?(.*?)\\end\{table\}", prefix_table_cap, txt, flags=re.S)

    # Convert tabularx -> tabular for clean pandoc parsing
    txt = re.sub(r"\\begin\{tabularx\}\{[^}]+\}\{([^}]+)\}",
                 lambda m: "\\begin{tabular}{" + m.group(1).replace("X", "p{6cm}") + "}", txt)
    txt = txt.replace("\\end{tabularx}", "\\end{tabular}")

    # Convert centered title blocks in daftar_pustaka / lampiran to \chapter*
    txt = re.sub(
        r"\\begin\{center\}\s*\{\\fontsize\{14pt\}\{18pt\}\\selectfont\\bfseries\s*([^}]+)\\par\}\s*\\end\{center\}",
        lambda m: f"\n\n\\chapter*{{{m.group(1).strip()}}}\n\n",
        txt,
    )

    # Strip remaining labels
    txt = re.sub(r"\\label\{[^}]+\}", "", txt)
    return txt

body_parts = []
for fn, cnum in [
    ("chapters/bab1.tex", 1),
    ("chapters/bab2.tex", 2),
    ("chapters/bab3.tex", 3),
    ("chapters/bab4.tex", 4),
    ("chapters/daftar_pustaka.tex", None),
    ("chapters/lampiran.tex", None),
]:
    with open(os.path.join(REPO, fn), encoding="utf-8") as f:
        body_parts.append(preprocess_chapter(f.read(), chap_num=cnum))

wrapper_tex = r"""\documentclass[12pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb}
\usepackage{array,longtable,url}
\begin{document}
""" + "\n\n".join(body_parts) + "\n\\end{document}\n"

body_tex = os.path.join(WORK, "body.tex")
body_docx = os.path.join(WORK, "body.docx")
with open(body_tex, "w", encoding="utf-8") as f:
    f.write(wrapper_tex)

subprocess.run(["pandoc", body_tex, "-f", "latex", "-t", "docx", "-o", body_docx], cwd=WORK, check=True)

# 3. Extract Daftar Singkatan & Daftar Istilah from main TeX
with open(os.path.join(REPO, MAIN_TEX), encoding="utf-8") as f:
    main_tex = f.read()

def extract_gloss(marker):
    idx = main_tex.find(marker)
    if idx < 0:
        return []
    end = main_tex.find("\\end{longtable}", idx)
    rows = []
    for line in main_tex[idx:end].splitlines():
        line = line.strip()
        if "&" in line and not line.startswith("\\textbf") and not line.startswith("\\hline"):
            p1, p2 = line.split("&", 1)
            p2 = p2.replace("\\\\", "").strip()
            rows.append([clean_tex_str(p1), clean_tex_str(p2)])
    return rows

singkatan_rows = extract_gloss("DAFTAR SINGKATAN")
istilah_rows = extract_gloss("DAFTAR ISTILAH")

# 4. Open pandoc body.docx and enforce exact ITB Capstone Utama styling + frontmatter
doc = Document(body_docx)

def force_black_xml(el):
    for c in el.findall(".//" + qn("w:color")):
        c.set(qn("w:val"), "000000")
        for attr in ("w:themeColor", "w:themeShade", "w:themeTint"):
            if qn(attr) in c.attrib:
                del c.attrib[qn(attr)]

def png_size(path):
    with open(path, "rb") as f:
        hdr = f.read(24)
    return struct.unpack(">II", hdr[16:24])

def add_fitted_pic(run, path, max_w_in, max_h_in):
    w_px, h_px = png_size(path)
    w_in = max_w_in
    h_in = w_in * (h_px / w_px)
    if h_in > max_h_in:
        h_in = max_h_in
        w_in = h_in * (w_px / h_px)
    run.add_picture(path, width=Inches(w_in))

def set_table_borders(tbl, color="000000", sz="4"):
    tblPr = tbl._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    ))

def set_borderless(tbl):
    tblPr = tbl._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        '</w:tblBorders>'
    ))

def enforce_table_widths(tbl, col_twips):
    total_w = sum(col_twips)
    tblPr = tbl._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout", "w:tblInd"):
        old = tblPr.find(qn(tag))
        if old is not None:
            tblPr.remove(old)
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{total_w}" w:type="dxa"/>'))
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    old_grid = tbl._tbl.find(qn("w:tblGrid"))
    if old_grid is not None:
        tbl._tbl.remove(old_grid)
    grid_xml = f'<w:tblGrid {nsdecls("w")}>' + "".join(f'<w:gridCol w:w="{w}"/>' for w in col_twips) + '</w:tblGrid>'
    tblPr.addnext(parse_xml(grid_xml))
    for tr in tbl._tbl.findall(qn("w:tr")):
        c_cursor = 0
        for tc in tr.findall(qn("w:tc")):
            tcPr = tc.find(qn("w:tcPr"))
            if tcPr is None:
                tcPr = OxmlElement("w:tcPr")
                tc.insert(0, tcPr)
            gs = tcPr.find(qn("w:gridSpan"))
            span = int(gs.get(qn("w:val"))) if gs is not None else 1
            w_sum = sum(col_twips[c_cursor:c_cursor + span]) or col_twips[-1]
            old_w = tcPr.find(qn("w:tcW"))
            if old_w is not None:
                tcPr.remove(old_w)
            tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w_sum}" w:type="dxa"/>'))
            c_cursor += span

def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
    r._r.append(fld1); r._r.append(instr); r._r.append(fld2)

sec0 = doc.sections[0]
sec0.page_width = Cm(21.0)
sec0.page_height = Cm(29.7)
sec0.left_margin = Cm(3.17)
sec0.right_margin = Cm(3.17)
sec0.top_margin = Cm(2.54)
sec0.bottom_margin = Cm(2.54)
add_page_number_footer(sec0)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
normal.font.color.rgb = RGBColor(0, 0, 0)
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.space_after = Pt(4)
normal.paragraph_format.space_before = Pt(0)

for hname, hsz, halign in [
    ("Heading 1", 14, WD_ALIGN_PARAGRAPH.CENTER),
    ("Heading 2", 12, WD_ALIGN_PARAGRAPH.LEFT),
    ("Heading 3", 12, WD_ALIGN_PARAGRAPH.LEFT),
]:
    if hname in doc.styles:
        st = doc.styles[hname]
        st.font.name = "Times New Roman"
        st.font.size = Pt(hsz)
        st.font.bold = True
        st.font.color.rgb = RGBColor(0, 0, 0)
        force_black_xml(st._element)
        st.paragraph_format.alignment = halign
        st.paragraph_format.space_before = Pt(10)
        st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True
for st in doc.styles:
    if "Heading" in st.name or "Title" in st.name:
        force_black_xml(st._element)

# Process body paragraphs, sentinels, images, headings
paras_snapshot = list(doc.paragraphs)
first_body_p = paras_snapshot[0]
prev_was_pb = False

for p in paras_snapshot:
    txt = p.text.strip()
    if txt == "@@PAGEBREAK@@":
        p.text = ""
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        if p is not first_body_p and not prev_was_pb:
            p.add_run().add_break(WD_BREAK.PAGE)
            prev_was_pb = True
        else:
            p._element.getparent().remove(p._element)
        continue
    if txt:
        prev_was_pb = False

    if txt.startswith("@@IMG:"):
        stem = txt.split(":")[1].replace("@@", "").strip().replace("-", "_")
        p.text = ""
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(2)
        ip = os.path.join(IMG_DIR, f"{stem}.png")
        if os.path.exists(ip):
            add_fitted_pic(p.add_run(), ip, 5.65, 6.2)
        continue

    if txt.startswith("@@FIGCAP@@"):
        for t_el in p._element.findall(".//" + qn("w:t")):
            if t_el.text and "@@FIGCAP@@" in t_el.text:
                t_el.text = t_el.text.replace("@@FIGCAP@@", "")
                break
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(8)
        p.paragraph_format.line_spacing = 1.15
        for r in p.runs:
            r.font.name = "Times New Roman"; r.font.size = Pt(10.5); r.font.color.rgb = RGBColor(0, 0, 0)
        force_black_xml(p._element)
        continue

    if txt.startswith("@@TABCAP@@"):
        for t_el in p._element.findall(".//" + qn("w:t")):
            if t_el.text and "@@TABCAP@@" in t_el.text:
                t_el.text = t_el.text.replace("@@TABCAP@@", "")
                break
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.keep_with_next = True
        for r in p.runs:
            r.font.name = "Times New Roman"; r.font.size = Pt(10.5); r.font.bold = True; r.font.color.rgb = RGBColor(0, 0, 0)
        force_black_xml(p._element)
        continue

    for r in p.runs:
        r.font.name = "Times New Roman"
        if not (r.text and r.text.startswith("http")):
            r.font.color.rgb = RGBColor(0, 0, 0)
    if p.style.name.startswith("Heading"):
        force_black_xml(p._element)
        for r in p.runs:
            r.font.name = "Times New Roman"; r.font.bold = True; r.font.color.rgb = RGBColor(0, 0, 0)
    if p.style.name == "Heading 1" and " :: " in p.text:
        b_num, b_title = p.text.split(" :: ", 1)
        p.text = ""
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = p.add_run(b_num.strip() + "\n" + b_title.strip().upper())
        r1.font.name = "Times New Roman"; r1.font.size = Pt(14); r1.font.bold = True; r1.font.color.rgb = RGBColor(0, 0, 0)
    elif p.style.name == "Heading 1":
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.size = Pt(14)
    elif p.style.name == "Normal":
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5

# Border & fit ALL pandoc content tables strictly within 8280 dxa (5.75in)
for tbl in doc.tables:
    trs = tbl._tbl.findall(qn("w:tr"))
    if not trs:
        continue
    def row_col_cnt(tr):
        cnt = 0
        for tc in tr.findall(qn("w:tc")):
            tcPr = tc.find(qn("w:tcPr"))
            gs = tcPr.find(qn("w:gridSpan")) if tcPr is not None else None
            cnt += int(gs.get(qn("w:val"))) if gs is not None else 1
        return cnt
    ncols = max(row_col_cnt(tr) for tr in trs)
    if ncols == 0:
        continue
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, "000000", "4")
    col_lens = [8] * ncols
    for tr in trs:
        ci = 0
        for tc in tr.findall(qn("w:tc")):
            tcPr = tc.find(qn("w:tcPr"))
            gs = tcPr.find(qn("w:gridSpan")) if tcPr is not None else None
            span = int(gs.get(qn("w:val"))) if gs is not None else 1
            if span == 1 and ci < ncols:
                tl = len("".join(t.text or "" for t in tc.findall(".//" + qn("w:t"))).strip())
                col_lens[ci] = max(col_lens[ci], min(tl, 95))
            ci += span
    weights = [max(l ** 0.65, 3.0) for l in col_lens]
    wtot = sum(weights)
    col_twips = [max(560, int(8280 * w / wtot)) for w in weights]
    stot = sum(col_twips)
    col_twips = [int(c * 8280 / stot) for c in col_twips]
    enforce_table_widths(tbl, col_twips)
    fsz = 8.5 if ncols >= 4 else 9.5
    hp = int(fsz * 2)
    for r_idx, tr in enumerate(trs):
        trPr = tr.find(qn("w:trPr"))
        if trPr is None:
            trPr = OxmlElement("w:trPr"); tr.insert(0, trPr)
        trPr.append(OxmlElement("w:cantSplit"))
        if r_idx == 0:
            trPr.append(OxmlElement("w:tblHeader"))
        for tc in tr.findall(qn("w:tc")):
            tcPr = tc.find(qn("w:tcPr"))
            if tcPr is None:
                tcPr = OxmlElement("w:tcPr"); tc.insert(0, tcPr)
            for tag in ("w:tcMar", "w:vAlign", "w:shd"):
                old = tcPr.find(qn(tag))
                if old is not None:
                    tcPr.remove(old)
            tcPr.append(parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="35" w:type="dxa"/><w:bottom w:w="35" w:type="dxa"/><w:left w:w="65" w:type="dxa"/><w:right w:w="65" w:type="dxa"/></w:tcMar>'))
            tcPr.append(parse_xml(f'<w:vAlign {nsdecls("w")} w:val="top"/>'))
            if r_idx == 0:
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="EAEAEA"/>'))
            for p_el in tc.findall(qn("w:p")):
                pPr = p_el.find(qn("w:pPr"))
                if pPr is None:
                    pPr = OxmlElement("w:pPr"); p_el.insert(0, pPr)
                for tag in ("w:spacing", "w:jc"):
                    old = pPr.find(qn(tag))
                    if old is not None:
                        pPr.remove(old)
                pPr.append(parse_xml(f'<w:spacing {nsdecls("w")} w:before="20" w:after="20" w:line="264" w:lineRule="auto"/>'))
                pPr.append(parse_xml(f'<w:jc {nsdecls("w")} w:val="left"/>'))
                for r_el in p_el.findall(".//" + qn("w:r")):
                    rPr = r_el.find(qn("w:rPr"))
                    if rPr is None:
                        rPr = OxmlElement("w:rPr"); r_el.insert(0, rPr)
                    for tag in ("w:rFonts", "w:sz", "w:szCs", "w:color"):
                        old = rPr.find(qn(tag))
                        if old is not None:
                            rPr.remove(old)
                    rPr.append(parse_xml(f'<w:rFonts {nsdecls("w")} w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'))
                    rPr.append(parse_xml(f'<w:sz {nsdecls("w")} w:val="{hp}"/>'))
                    rPr.append(parse_xml(f'<w:szCs {nsdecls("w")} w:val="{hp}"/>'))
                    rPr.append(parse_xml(f'<w:color {nsdecls("w")} w:val="000000"/>'))
                    if r_idx == 0 and rPr.find(qn("w:b")) is None:
                        rPr.append(OxmlElement("w:b"))

# 5. Prepend exact Capstone Utama Frontmatter
anchor = doc.paragraphs[0]
JUDUL = "PENGEMBANGAN SISTEM NAVIGASI VISUAL OTONOM BERBASIS H-JEPA DENGAN AKSELERASI PERANGKAT KERAS NEUROMORPHIC-INSPIRED PADA KENDARAAN OTONOM BERSKALA KECIL"

def insert_para_before(ref_p, text="", bold=False, italic=False, size=12,
                       align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=4, line_spacing=1.5):
    p = ref_p.insert_paragraph_before()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def insert_pb(ref_p):
    p = ref_p.insert_paragraph_before()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_break(WD_BREAK.PAGE)

def insert_table_before(ref_p, rows_data, col_widths, bordered=True, header_bold=True, font_sz=10, center_cols=()):
    tbl = doc.add_table(rows=len(rows_data), cols=len(col_widths))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    if bordered:
        set_table_borders(tbl, "000000", "4")
    else:
        set_borderless(tbl)
    enforce_table_widths(tbl, [int(w * 1440) for w in col_widths])
    for r_i, r_vals in enumerate(rows_data):
        for c_i, val in enumerate(r_vals):
            cell = tbl.cell(r_i, c_i)
            tcPr = cell._tc.find(qn("w:tcPr"))
            if tcPr is None:
                tcPr = OxmlElement("w:tcPr"); cell._tc.insert(0, tcPr)
            tcPr.append(parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="40" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tcMar>'))
            if bordered and header_bold and r_i == 0:
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="EAEAEA"/>'))
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i in center_cols else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            r.font.size = Pt(font_sz)
            r.font.bold = (header_bold and r_i == 0)
            r.font.color.rgb = RGBColor(0, 0, 0)
    ref_p._element.addprevious(tbl._tbl)

# Page 1: Halaman Sampul
insert_para_before(anchor, JUDUL, bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=24)
insert_para_before(anchor, "Proposal Tugas Akhir - Capstone", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
insert_para_before(anchor, "Disusun sebagai syarat kelulusan mata kuliah\nIF4091/Penyusunan Proposal", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=24)
insert_para_before(anchor, "Oleh", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
insert_para_before(anchor, "13523048 - Brian Albar Hadian\n13523093 - Karol Yangqian Poetracahya", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=22)
p_logo = insert_para_before(anchor, "", align=WD_ALIGN_PARAGRAPH.CENTER, space_after=36)
p_logo.add_run().add_picture(os.path.join(REPO, "assets", "logo_itb.png"), width=Inches(1.1))
insert_para_before(anchor, "PROGRAM STUDI TEKNIK INFORMATIKA\nSEKOLAH TEKNIK ELEKTRO DAN INFORMATIKA\nINSTITUT TEKNOLOGI BANDUNG\nDesember 2026",
                   bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=24, space_after=0)
insert_pb(anchor)

# Page 2: Lembar Persetujuan
insert_para_before(anchor, JUDUL, bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=16)
insert_para_before(anchor, "Proposal Tugas Akhir - Capstone", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=14)
insert_para_before(anchor, "Oleh\n13523048 - Brian Albar Hadian\n13523093 - Karol Yangqian Poetracahya\nProgram Studi Teknik Informatika\nSekolah Teknik Elektro dan Informatika\nInstitut Teknologi Bandung",
                   size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=18)
insert_para_before(anchor, "Bandung, 18 Desember 2026\nMengetahui,", size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12)
insert_table_before(anchor, [
    ["Pembimbing I,\n\n\n\nIr. Robithoh Annur, S.T., M.Eng., Ph.D.\nNIP. 122110015",
     "Pembimbing II,\n\n\n\nDr.Eng. Ir. Infall Syafalni, S.T., M.Sc.\nNIP. 198707072019031028"]
], [2.87, 2.87], bordered=False, header_bold=False, font_sz=11.5, center_cols=(0, 1))
insert_para_before(anchor, "\nPembimbing III,\n\n\n\nAnggera Bayuwindra, S.T., M.T., Ph.D.\nNIP. 122110014",
                   size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=0)
insert_pb(anchor)

# Page 3: Lembar Identitas
insert_para_before(anchor, "LEMBAR IDENTITAS\nTUGAS AKHIR CAPSTONE", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12)
insert_para_before(anchor, "Judul Proyek TA: Pengembangan Sistem Navigasi Visual Otonom Berbasis H-JEPA dengan Akselerasi Perangkat Keras Neuromorphic-Inspired pada Kendaraan Otonom Berskala Kecil", size=11.5, space_after=4)
insert_para_before(anchor, "Project Owner: Dr.Eng. Ir. Infall Syafalni, S.T., M.Sc. dan Anggera Bayuwindra, S.T., M.T., Ph.D.", size=11.5, space_after=8)
insert_para_before(anchor, "Anggota Tim dan Pembagian Peran:", bold=True, size=11.5, space_after=4)
insert_table_before(anchor, [
    ["No.", "NIM", "Nama", "Peran"],
    ["1", "13523048", "Brian Albar Hadian", "Perancangan dan evaluasi alokasi arsitektur hibrida ANN-SNN pada sembilan modul H-JEPA tiga tingkat, perancangan arsitektur digital FPGA (datapath, dataflow, pipeline, memori, dan manajemen aktivitas spike-aware), serta sintesis, integrasi PS-PL, dan karakterisasi kinerja pada AMD Kria KR260."],
    ["2", "13523093", "Karol Yangqian Poetracahya", "Perancangan, pelatihan offline, optimasi perangkat edge (Jetson Orin Nano 8 GB), dan validasi kalang tertutup sistem long-horizon visual navigation planning tanpa peta berbasis H-JEPA tiga tingkat dan persistence-gated residual reuse pada digital twin MuJoCo serta platform uji Hiwonder JetAuto."],
], [0.45, 0.95, 1.55, 2.80], bordered=True, header_bold=True, font_sz=9.5, center_cols=(0,))
insert_para_before(anchor, "\nBandung, 18 Desember 2026\nMengetahui,", size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
insert_table_before(anchor, [
    ["Pembimbing I,\n\n\nIr. Robithoh Annur, S.T., M.Eng., Ph.D.\nNIP. 122110015",
     "Pembimbing II,\n\n\nDr.Eng. Ir. Infall Syafalni, S.T., M.Sc.\nNIP. 198707072019031028"]
], [2.87, 2.87], bordered=False, header_bold=False, font_sz=11, center_cols=(0, 1))
insert_para_before(anchor, "\nPembimbing III,\n\n\nAnggera Bayuwindra, S.T., M.T., Ph.D.\nNIP. 122110014",
                   size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=0)
insert_pb(anchor)

# Daftar Isi
insert_para_before(anchor, "DAFTAR ISI", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
if toc_entries:
    toc_rows = []
    for kind, title, page in toc_entries:
        indent = "" if kind == "chapter" else ("    " if kind == "section" else "        ")
        toc_rows.append([indent + title, page])
    insert_table_before(anchor, toc_rows, [5.15, 0.60], bordered=False, header_bold=False, font_sz=10.5, center_cols=(1,))
insert_pb(anchor)

# Daftar Lampiran
insert_para_before(anchor, "DAFTAR LAMPIRAN", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
insert_table_before(anchor, [
    ["Lampiran A. Dokumen Kelengkapan Proyek Capstone", pageref_map.get("app:kelengkapan", "-")],
    ["    A.1 Rencana Umum Proyek Bersama", pageref_map.get("app:rencana-umum", "-")],
    ["    A.2 Spesifikasi Kebutuhan Sistem Terpadu", pageref_map.get("app:spesifikasi", "-")],
    ["    A.3 Rancangan Sistem dan Antarmuka Antar-Subsistem", pageref_map.get("app:rancangan", "-")],
    ["    A.4 Rencana Pengujian Sistem dan Pengujian Integrasi", pageref_map.get("app:pengujian", "-")],
], [5.15, 0.60], bordered=False, header_bold=False, font_sz=11, center_cols=(1,))
insert_pb(anchor)

# Daftar Gambar
insert_para_before(anchor, "DAFTAR GAMBAR", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
if lof_entries:
    insert_table_before(anchor, [["Gambar " + t, p] for _, t, p in lof_entries], [5.15, 0.60], bordered=False, header_bold=False, font_sz=10.5, center_cols=(1,))
insert_pb(anchor)

# Daftar Tabel
insert_para_before(anchor, "DAFTAR TABEL", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
if lot_entries:
    insert_table_before(anchor, [["Tabel " + t, p] for _, t, p in lot_entries], [5.15, 0.60], bordered=False, header_bold=False, font_sz=10.5, center_cols=(1,))
insert_pb(anchor)

# Daftar Singkatan
insert_para_before(anchor, "DAFTAR SINGKATAN", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
insert_table_before(anchor, [["Singkatan", "Kepanjangan"]] + singkatan_rows, [1.45, 4.30], bordered=True, header_bold=True, font_sz=9.5)
insert_pb(anchor)

# Daftar Istilah
insert_para_before(anchor, "DAFTAR ISTILAH", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
insert_table_before(anchor, [["Istilah", "Penjelasan Singkat"]] + istilah_rows, [1.85, 3.90], bordered=True, header_bold=True, font_sz=9.5)
insert_pb(anchor)

out_docx = os.path.join(REPO, "Proposal_Capstone_Utama.docx")
doc.save(out_docx)
print("SAVED:", out_docx, os.path.getsize(out_docx))
