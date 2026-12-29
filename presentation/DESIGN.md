# Anthropic-Inspired Presentation Design System (`DESIGN.md`)

> **Scope:** Implementation-ready visual and structural specification for 16:9 PowerPoint (`13.333" × 7.5"`) technical presentations and vector/Matplotlib figures, derived from live CSS token extraction and visual inspection of Anthropic's research and engineering pages.
> **Constraint:** Specification only—no PPTX generation code is included in this document.

---

## Source Provenance

All color tokens, typography stacks, border weights, radii, and layout ratios in this system were extracted directly from Anthropic's live stylesheets (`/_next/static/chunks/*.css`) and visually audited across five reference pages:

1. `https://www.anthropic.com/research/team/interpretability`
2. `https://www.anthropic.com/engineering`
3. `https://www.anthropic.com/research/natural-language-autoencoders`
4. `https://www.anthropic.com/research/claude-electronics-design`
5. `https://www.anthropic.com/research/components-of-agent-memory`

Curated visual evidence is stored in [`refs/screenshots/`](refs/screenshots/) (indexed at the end of this document).

---

## 1. Color System *(Locked: Deep Pine & Warm Ochre + Oxblood Crimson & Slate Steel)*

Our locked presentation palette preserves Anthropic's **warm alabaster/ivory neutral architecture** (`#FAF9F5` / `#F5F4ED` / `#E8E6DC`, warm charcoal ink `#141413`, hairline stone dividers `#DEDCD1`) while replacing Anthropic's clay-orange brand color with an original scientific-journal palette:

- **Deep Pine (`#2B6E5C` / `#1E5244`)** — Primary accent for positive highlights, featured mechanisms, and the proposed method.
- **Warm Ochre (`#C7823B`)** — Secondary accent for minor details, callout markers, and benchmark reference lines.
- **Oxblood Crimson (`#9E3B3B` / `#7D2A2A`)** — Negative/contrast accent for gaps, bottlenecks, failure cases, and regressions (carried over from *Warm Parchment & Oxblood*).
- **Slate Steel (`#466D8A`)** — Supporting cool accent for multi-series, multi-class, and multi-component diversity (carried over from *Warm Parchment & Oxblood*).

### 1.1 Canvas, Surface, Ink & Border Tokens

| Role | Token Name | Exact Hex | RGB | Usage in Slides |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Canvas** | `ivory-canvas` | `#FAF9F5` | `250, 249, 245` | Default slide background; inner clean diagram canvas |
| **Secondary Card / Surface** | `ivory-card` | `#F5F4ED` | `245, 244, 237` | Nested container cards, code blocks, callout panels, table header |
| **Outer Figure Mat** | `stone-mat` | `#E8E6DC` | `232, 230, 220` | Outer framing mat around architecture diagrams & chart cards; inline code pills |
| **Pure White Inset** | `paper-white` | `#FFFFFF` | `255, 255, 255` | Inner sub-cards inside `#F5F4ED` / `#E8E6DC` mats when 3-level nesting is needed |
| **Dark Contrast Surface** | `slate-dark` | `#141413` | `20, 20, 19` | Optional section-divider slides, active segmented pill, dark inline icon badges |
| **Primary Ink** | `ink-primary` | `#141413` | `20, 20, 19` | Slide titles, section headings, primary body copy, key data values |
| **Secondary Ink** | `ink-secondary` | `#30302E` | `48, 48, 46` | Supporting body prose, diagram node body text, inline code text |
| **Muted / Tertiary Ink** | `ink-muted` | `#5E5D59` | `94, 93, 89` | Kickers/eyebrows, axis titles, tick labels, figure captions, footnotes |
| **Quaternary / Dimmed Ink** | `ink-dim` | `#87867F` | `135, 134, 127` | Inactive/dimmed diagram layers, neutral arrow strokes, cross (`✗`) markers |
| **Hairline Border (Primary)** | `border-strong` | `#C2C0B6` | `194, 192, 182` | Focused neutral boxes, axis baselines, table header rules |
| **Hairline Border (Default)** | `border-hairline` | `#DEDCD1` | `222, 220, 209` | Section dividers, card outlines, horizontal chart gridlines, table row rules |
| **Hairline Border (Subtle)** | `border-subtle` | `#F0EEE6` | `240, 238, 230` | Ultra-faint internal subdivisions inside white/ivory panels |
| **Chart Outline Ink** | `chart-stroke` | `#3D3D3A` | `61, 61, 58` | 1px bar outlines, error bar caps, despined axis ticks |
| **Baseline Neutral Fill** | `cloud-light` | `#D1CFC5` | `209, 207, 197` | Hatched neutral baseline bars |

### 1.2 Locked Semantic Accents & Exact 12% / 15% Tint Fills

All 12% and 15% tint fills below are exact alpha-composited hex values blended over the primary `#FAF9F5` canvas (`C_out = α·C_fg + (1−α)·#FAF9F5`).

| Semantic Role | Accent Token | Stroke / Solid Hex | 12% Tint Fill | 15% Tint Fill | Slide Usage |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Primary / Positive / Proposed** | `pine-primary` | `#2B6E5C` | `#E1E8E3` | `#DBE4DE` | Active diagram subsystem, proposed method bars, highlighted table row, `✓` markers |
| **Primary Deep / Emphasis** | `pine-deep` | `#1E5244` | `#E0E5E0` | `#D9E0DA` | Kickers, dashed bottleneck stroke, active arrows, key headers |
| **Secondary / Minor Details** | `ochre-accent` | `#C7823B` | `#F4EBDF` | `#F2E7D9` | Minor highlight nodes, reference benchmark lines, orbital accents |
| **Negative / Gaps / Issues** | `crimson-accent` | `#9E3B3B` | `#EFE2DF` | `#ECDCD9` | Gaps, bottlenecks, failures, ablations/regressions, negative deltas |
| **Negative Deep / Emphasis** | `crimson-deep` | `#7D2A2A` | `#EBE0DD` | `#E7DAD7` | High-contrast warning labels, critical bottleneck borders |
| **Multi-Series Cool Accent** | `slate-steel` | `#466D8A` | `#E4E8E8` | `#DFE4E5` | Multi-class/multi-object comparison series, secondary architecture lanes |
| **Neutral Baseline / Control** | `oat-neutral` | `#B0AEA5` | `#F1F0EB` | `#EFECE5` | Desaturated baselines, control series, disabled states |

> **Color Discipline Rule:** Default slides use **1 primary accent (`#2B6E5C` Deep Pine) + 1 supporting accent (`#C7823B` Warm Ochre)** against the `#FAF9F5` / `#F5F4ED` / `#E8E6DC` neutral foundation. Introduce **Oxblood Crimson (`#9E3B3B`)** specifically for contrast against Pine (gaps, bottlenecks, errors, regressions) and **Slate Steel (`#466D8A`)** when distinguishing 3–4 concurrent series/components. Keep hatched/dashed baselines neutral (`#D1CFC5` / `#87867F`).

---

## 2. Typography & Web-to-Projector Scaling

### 2.1 Extracted Web Font Pairing & Installable Slide Equivalents

Anthropic's web properties load four custom font families (`@font-face` in `3l5qsi0ymqnv1.css`):

| Role | Anthropic Web Family | Observed Web Usage | Primary Installable Slide Font | Universal System Fallback |
| :--- | :--- | :--- | :--- | :--- |
| **Editorial Serif** | `anthropicSerif` (Regular 400, Italic) | Hero narrative statements (`h1` body), article prose (`p`), equation/quote callouts, scatter chart titles | **Lora** (or **Source Serif 4**) | **Georgia** |
| **UI / Structural Sans** | `anthropicSans` (Regular 400, Medium 500, Semibold 600, Bold 700) | Section headings (`h2`/`h3`), card titles, diagram node labels, chart axis/data labels, captions | **Inter** (or **DM Sans**) | **Arial** / **Segoe UI** |
| **Technical Monospace** | `anthropicMono` / `jetBrainsMono` (Regular 400, Medium 500) | Uppercase kickers (`FIGURE 1`, `30 · ARTICLES`), slide/carousel counters (`01 / 03`), filenames (`MEMORY.md`), code snippets | **JetBrains Mono** | **Consolas** / **Courier New** |

> **Signature Editorial Pairing:** Mirroring `01_interp_hero_and_intro.png` and `05_nla_hero.png`, hero/cover slides may combine a **Bold Sans** lead phrase with a **Regular Serif** thesis clause, while technical content slides use **Bold Sans** for crisp scannable titles, **Sans or Serif** for body prose, and **Uppercase Mono** for kickers and figure indices.

### 2.2 Explicit 16:9 PowerPoint (`13.333" × 7.5"`) Projector Font Scale

Web sizes (`11px–38px` at `1105–1280px` viewport) are scaled upward for room-distance projector legibility. **Hard floors:** body text is **≥ 18pt**; chart, diagram, and caption labels are **≥ 14pt** (only bottom-edge source footnotes may use `12pt` when space-constrained, preferring `14pt`).

| Hierarchy Level | Web Reference (`1280px`) | Slide Font Family | Slide Size (pt) | Weight | Line Height | Tracking / Case | Color |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Cover / Hero Display** | `38.4px` (`clamp(25,48)`) | Serif (Regular) + Sans (Bold lead) | **40–44 pt** | 400 / 700 | `1.15` | `-0.01em` / Sentence | `#141413` |
| **Slide Title (H1)** | `30.1px` (`clamp(25,36)`) | Sans (`Inter` / `Arial`) | **28–32 pt** | 700 (Bold) | `1.15` | `-0.01em` / Sentence | `#141413` |
| **Section / Card Heading (H2)** | `21.2–24.8px` | Sans (`Inter` / `Arial`) | **22–24 pt** | 700 (Bold) | `1.20` | `0em` / Sentence | `#141413` |
| **Lead / Takeaway Callout** | `28px` (`.article-summary`) | Serif (`Lora` / `Georgia`) | **20–22 pt** | 400 (Regular) | `1.35` | `0em` / Sentence | `#141413` |
| **Body Text (Floor: ≥ 18pt)** | `16.5px` (`.post-text`) | Sans (`Inter`) or Serif (`Lora`) | **18–20 pt** | 400 (Regular) | `1.40` | `0em` / Sentence | `#30302E` |
| **Kicker / Eyebrow** | `11–13px` (`caption-mono`) | Mono (`JetBrains Mono` / `Consolas`) | **14 pt** | 500 (Medium) | `1.20` | `+0.06em` / `UPPERCASE` | `#5E5D59` |
| **Diagram Node Title** | ~`14–16px` in figure | Sans (`Inter` / `Arial`) | **16 pt** | 600 (Semibold) | `1.20` | `0em` / Sentence | `#141413` |
| **Diagram Node Sublabel / Chart Label (Floor: ≥ 14pt)** | ~`12–13px` in figure | Sans (`Inter` / `Arial`) | **14–15 pt** | 400–500 | `1.25` | `0em` / Sentence | `#5E5D59` |
| **Inline Code / Filename Pill** | `13.2px` (`80%` mono) | Mono (`JetBrains Mono` / `Consolas`) | **14–15 pt** | 400 (Regular) | `1.20` | `0em` / Exact | `#30302E` on `#E8E6DC` |
| **Bottom Footnote / Source / Slide Index** | `11–13px` (`figcaption`) | Sans (source) / Mono (`01 / 12`) | **12–14 pt** | 400 (Regular) | `1.25` | `+0.02em` | `#5E5D59` |

---

## 3. Grid & Whitespace Rules

Anthropic's desktop layout uses a **12-column CSS grid** (`--grid-margin: 80px`, `--grid-gutter: 16px`, `--section-space-sm/md/lg: 48/64/96px`). Below is the exact 16:9 PowerPoint (`13.333" × 7.500"`) translation.

### 3.1 Canvas & Margin Constants

| Parameter | Value (inches) | Value (pt) | Notes |
| :--- | :--- | :--- | :--- |
| Slide Width × Height | `13.333" × 7.500"` | `960 × 540 pt` | Standard 16:9 Widescreen |
| Left / Right Margin | `0.667"` (`0.666"` right) | `48 pt` | `5.0%` of slide width |
| Usable Content Width | `12.000"` | `864 pt` | `13.333" − 2 × 0.667"` |
| Top Margin | `0.450"` | `32.4 pt` | Above kicker baseline |
| Bottom Margin | `0.320"` | `23.0 pt` | Below footnote baseline |
| Column Count | `12` | — | Exact parity with Anthropic web |
| Column Width (`col_w`) | `0.835"` | `60.12 pt` | `12 × 0.835" = 10.020"` |
| Gutter Width (`gutter`) | `0.180"` | `12.96 pt` | `11 × 0.180" = 1.980"` |
| Column Pitch (`step`) | `1.015"` | `73.08 pt` | `col_w + gutter` |

### 3.2 Exact 12-Column X-Coordinates (in Inches)

Formula: `x_start(c) = 0.667 + (c - 1) × 1.015`, `width(n) = n × 0.835 + (n - 1) × 0.180`.

| Col | `x_start` | `x_end` | Common Layout Span | Columns | `x_start` | Width |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | `0.667"` | `1.502"` | **Full-Width Canvas / Mat** | `1–12` | `0.667"` | `12.000"` |
| **2** | `1.682"` | `2.517"` | **Editorial Split (Left 4-Col)** | `1–4` | `0.667"` | `3.880"` |
| **3** | `2.697"` | `3.532"` | **Editorial Split (Right 8-Col)** | `5–12` | `4.727"` | `7.940"` |
| **4** | `3.712"` | `4.547"` | **Symmetric 2-Up Left (Before)** | `1–6` | `0.667"` | `5.910"` |
| **5** | `4.727"` | `5.562"` | **Symmetric 2-Up Right (After)** | `7–12` | `6.757"` | `5.910"` |
| **6** | `5.742"` | `6.577"` | **3-Column Equal Grid** | `1–4`, `5–8`, `9–12` | `0.667"`, `4.727"`, `8.787"` | `3.880"` each |
| **7** | `6.757"` | `7.592"` | **4-Column Equal Grid** | `1–3`, `4–6`, `7–9`, `10–12` | `0.667"`, `3.712"`, `6.757"`, `9.802"` | `2.865"` each |
| **8** | `7.772"` | `8.607"` | **Centered Focus Column** | `3–10` | `2.697"` | `7.940"` |
| **9** | `8.787"` | `9.622"` | **Left Primary + Right Callout** | `1–7` + `8–12` | `0.667"` + `7.772"` | `6.925"` + `4.895"` |
| **10** | `9.802"` | `10.637"` | **Footnote Zone (Left 10-Col)** | `1–10` | `0.667"` | `9.970"` |
| **11** | `10.817"` | `11.652"` | **Slide Counter (Right 2-Col)** | `11–12` | `10.817"` | `1.850"` |
| **12** | `11.832"` | `12.667"` | — | — | — | — |

### 3.3 Vertical Slide Zones (`7.500"` Height)

```text
y = 0.000" ── Top Edge
y = 0.450" ── ┌─ HEADER / KICKER ZONE (h = 0.950") ──────────────────────────┐
              │  [Kicker: 14pt Mono Uppercase, y = 0.450", h = 0.240"]       │
              │  [Slide Title: 28–32pt Bold Sans, y = 0.710", h = 0.580"]    │
y = 1.400" ── └─ Optional 1pt Hairline Divider (#DEDCD1) ────────────────────┘
              (0.200" vertical breathing room)
y = 1.600" ── ┌─ PRIMARY CONTENT ZONE (h = 5.050") ──────────────────────────┐
              │  Diagrams, charts, editorial prose, or 2-column comparisons  │
              │  (Must leave ≥ 30% of total slide area as open whitespace)   │
y = 6.650" ── └──────────────────────────────────────────────────────────────┘
              (0.200" vertical breathing room)
y = 6.850" ── ┌─ FOOTNOTE / SOURCE ZONE (h = 0.330") ────────────────────────┐
              │  Cols 1–10: Source / methodology note (12–14pt, #5E5D59)     │
              │  Cols 11–12: Slide counter `04 / 15` (14pt Mono, right)      │
y = 7.180" ── └──────────────────────────────────────────────────────────────┘
y = 7.500" ── Bottom Edge (0.320" bottom margin)
```

### 3.4 Whitespace Mandate (≥ 30%)

- **Minimum Open Canvas:** At least **30% of the total `13.333" × 7.500"` slide area (`≥ 30 sq. in.`)** must remain unoccupied `#FAF9F5` canvas (including outer margins, inter-zone breathing gaps, gutters, and generous internal card padding).
- **Internal Card Padding:** Minimum `0.22"` (`16 pt`) inside nested diagram mats (`#E8E6DC` -> `#FAF9F5`) and `0.18"` (`13 pt`) inside content cards (`#F5F4ED`).
- **Text Density Cap:** Maximum **55–70 words** of body prose per content slide; never stack more than 3 horizontal tiers or 4 vertical columns on a single slide.

---

## 4. Diagram Grammar

Grounded in `06_nla_architecture_diagram.png`, `07_nla_annotated_transcript.png`, `15_memory_hierarchy_diagram.png`, and `18_memory_multiagent_before_after.png`.

### 4.1 Nested Container Hierarchy (Flat Depth, Zero Shadows)

1. **Level 0 — Slide Canvas:** `#FAF9F5`.
2. **Level 1 — Outer Figure Mat (Optional):** `#E8E6DC`, corner radius `0.08"` (`6 pt` / web `4px–8px`), no stroke (or `0.75 pt` `#DEDCD1`), internal padding `0.22"`.
3. **Level 2 — Inner Diagram Canvas:** `#FAF9F5` or `#FFFFFF`, corner radius `0.12"` (`8–9 pt`), `0.75 pt` `#DEDCD1` border or borderless inset.
4. **Level 3 — System Boundary / Grouping Box:**
   - **Active / Highlighted Subsystem** (e.g., `Memory & Latent Belief`): `12%` Deep Pine tint fill (`#E1E8E3`), `1 pt` (`1px`) solid `#2B6E5C` border, corner radius `0.12"`, bold colored header label (`#1E5244`, `14–16 pt`) top-left inside box.
   - **Logical / Conceptual / Latent Boundary** (e.g., `Latent Task-State Bottleneck`): `#FAF9F5` or `#FFFFFF` fill with **`1 pt` dashed stroke** (`dash: 4pt, gap: 3pt`) in `#87867F`, `#1E5244`, or `#9E3B3B` (when highlighting a bottleneck/failure).
5. **Level 4 — Component / Node Box:**
   - Neutral node: `#F5F4ED` fill, `1 pt` solid `#87867F` or `#C2C0B6` stroke, corner radius `0.08"`.
   - Active/focused node (progressive disclosure): `#E1E8E3` fill, `1 pt` solid `#2B6E5C` stroke; **dim inactive siblings** to `#F5F4ED` fill + `#B0AEA5` stroke + `#87867F` text.

### 4.2 Stroke Rules: Solid vs. Dashed

| Stroke Style | Width | Color | Semantic Meaning |
| :--- | :--- | :--- | :--- |
| **Solid Hairline** | `1.0 pt` (web `1px`) | `#87867F` / `#C2C0B6` | Concrete module, persistent storage, direct data flow |
| **Solid Accent** | `1.0–1.5 pt` | `#2B6E5C` / `#1E5244` | Active path, proposed mechanism, positive highlight |
| **Solid Contrast** | `1.0–1.5 pt` | `#9E3B3B` / `#C7823B` | Gap/failure/bottleneck (`#9E3B3B`) or minor detail/output (`#C7823B`) |
| **Dashed (`4pt / 3pt`)** | `1.0 pt` | `#87867F` or `#1E5244` | Abstract boundary, latent bottleneck, async process, baseline reference |
| **Subtle Divider** | `0.75 pt` | `#DEDCD1` | Internal compartment separator within a card |

### 4.3 Orthogonal Arrows & Connectors

- **Strict Orthogonal Routing:** All architecture connectors use **horizontal and vertical segments with crisp 90° bends** (or tight `0.06"` rounded elbow corners as in `15_memory_hierarchy_diagram.png`). Diagonal straight lines are forbidden in system diagrams (curved arcs are permitted only for bipartite link graphs or bottom-edge loss/feedback loops like NLA Fig 2).
- **Arrowheads:** Small, open-V or sleek stealth arrowheads (`length: 6 pt`, `width: 4 pt`), `1.0–1.25 pt` stroke, matching the line color (`#87867F` neutral, `#1E5244` active, `#9E3B3B` error/gap).
- **Fan-In / Fan-Out:** Shared bus bars with centered junction elbows (as in `18_memory_multiagent_before_after.png`), never tangled crossing lines.

### 4.4 Monochrome Micro-Icons

- Place small (`0.28" × 0.28"` to `0.36" × 0.36"`), **1-color thin-stroke (`1.0–1.25 pt`)** vector glyphs inside the right-hand slot of component nodes to visually encode data type (e.g., single document page, stacked notes, 4-node mini graph, horizontal log lines in `15_memory_hierarchy_diagram.png`).
- **Color rule:** `#5E5D59` or `#87867F` in neutral nodes; `#1E5244` in active Deep Pine nodes; `#7D2A2A` in Crimson warning nodes. Never use multi-color clip art, 3D icons, or emoji.

### 4.5 Equation Placement & Styling

Grounded in `06_nla_architecture_diagram.png`:
- **Placement:** Anchor objective/loss equations **outside the node boxes**, centered directly along the feedback arc or in a dedicated clean horizontal band immediately below the pipeline (never crammed inside a small flowchart box).
- **Typography:** Render mathematical symbols in **Serif Italic** (`Lora Italic` / `Georgia Italic` / LaTeX `Computer Modern` or `STIX`) with upright Roman prose lead-in (`We minimize ‖h_l − ĥ_l‖₂²`) in `#141413` at `16–18 pt`.
- **Callout Container (if standalone):** `#F5F4ED` pill/card with `1 pt` `#DEDCD1` hairline border and `0.20"` padding—no heavy tinted callout banners.

---

## 5. Chart Grammar (Matplotlib / Vector)

Grounded in `08_nla_grouped_bar_chart.png`, `11_elec_scatter_pareto.png`, `16_memory_hatched_bar_and_line.png`, and `17_memory_ablation_charts.png`. All charts must be exported as **SVG or 300-DPI transparent-canvas PNG** matching `#FAF9F5` (or `#FFFFFF` inside an `#E8E6DC` mat).

### 5.1 Structural Rules

1. **Despined Axes:** Always hide top and right spines (`spines['top'].set_visible(False)`, `spines['right'].set_visible(False)`). For clean scatter plots (`11_elec_scatter_pareto.png`), hide the left spine as well and retain only the bottom baseline (`#C2C0B6`, `0.8 pt`).
2. **Horizontal-Only Faint Gridlines:** Enable Y-axis major gridlines only (`axis='y'`), solid `0.75 pt`, color `#E8E6DC` or `#DEDCD1`, `zorder=0`. **Never draw vertical gridlines** (except a single vertical dashed milestone marker if annotated).
3. **Hatched & Dashed Neutral Baselines:**
   - **Bar baselines:** Use diagonal white/ivory hatching (`hatch='////'`, `alpha=0.55–0.70`) or neutral `#D1CFC5` fill with `#87867F` outline to distinguish stateless/control baselines from solid proposed-method bars (`16_memory_hatched_bar_and_line.png`).
   - **Line & threshold baselines:** Use dashed strokes (`linestyle='--'`, `linewidth=1.25`, `color='#87867F'` or matching desaturated series hue) for baselines and horizontal reference benchmarks (`17_memory_ablation_charts.png`).
4. **Direct Inline Labels (No Boxed Legends):**
   - Place exact numeric values (`26%`, `0.838`) directly above bar tops / error-bar caps (`14 pt`, `#141413` or `#30302E`).
   - Label line endpoints and scatter points directly beside the curve/dot in the matching series color (`14 pt`, as in `11_elec_scatter_pareto.png` and `16_memory_hatched_bar_and_line.png`).
   - If a 2-item key is strictly required (e.g., solid vs. hatched pattern key in Fig 3), place a minimal borderless or hairline-framed (`#DEDCD1`, `#FAF9F5` fill) 2-row key in open upper-right whitespace—never a cluttered multi-row boxed legend overlapping data.
5. **Thin Capped Error Bars:** Use `linewidth=1.0`, `capsize=3.5`, `capthick=1.0`, `ecolor='#3D3D3A'` (as in `08_nla_grouped_bar_chart.png`).
6. **Bar & Series Palette (Ordered Categorical — Locked):**
   1. `#2B6E5C` (Deep Pine — primary / proposed method / positive)
   2. `#466D8A` (Slate Steel — secondary cool series / class B)
   3. `#C7823B` (Warm Ochre — tertiary / minor details / reference lines)
   4. `#9E3B3B` (Oxblood Crimson — contrast / gaps / bottlenecks / regressions)
   5. `#B0AEA5` / `#D1CFC5` (Warm Gray — neutral baseline / control)
   - Bar outlines: `edgecolor='#3D3D3A'`, `linewidth=0.75–0.85`.

### 5.2 Ready-to-Use Matplotlib `rcParams` Specification

```python
ANTHROPIC_MPL_RC = {
    "figure.facecolor": "#FAF9F5",
    "axes.facecolor": "#FAF9F5",
    "axes.edgecolor": "#C2C0B6",
    "axes.linewidth": 0.8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": "#DEDCD1",
    "grid.linewidth": 0.75,
    "grid.linestyle": "-",
    "axes.axisbelow": True,
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "Arial", "DejaVu Sans"],
    "font.size": 14,              # Hard floor: >= 14pt on slide
    "axes.titlesize": 18,
    "axes.titleweight": "bold",
    "axes.titlecolor": "#141413",
    "axes.labelsize": 14,
    "axes.labelcolor": "#5E5D59",
    "xtick.labelsize": 14,
    "ytick.labelsize": 14,
    "xtick.color": "#5E5D59",
    "ytick.color": "#5E5D59",
    "xtick.major.size": 0,        # Clean tickless look (or 3pt max)
    "ytick.major.size": 0,
    "legend.frameon": False,      # Prefer direct inline labels
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.facecolor": "#FAF9F5",
}
```

---

## 6. Anti-Slop Negative Constraints

The following visual anti-patterns are **strictly forbidden** across all slides, diagrams, and charts:

1. **No Drop Shadows or Outer Glows:** Zero `box-shadow`, PowerPoint preset shadows, bevels, reflections, or neon glows on cards, diagram boxes, bars, or text. Depth is communicated exclusively through flat surface stepping (`#FAF9F5` -> `#F5F4ED` -> `#E8E6DC`) and `0.75–1 pt` hairline borders (`#DEDCD1` / `#C2C0B6`).
2. **No Dark/Mesh Gradients or Glassmorphism:** No purple-blue AI gradients, radial spotlight backgrounds, frosted-glass blur cards, or glossy/3D-extruded shapes. All fills are flat solid colors or flat 10–15% tints.
3. **No Bullet-Point Icon Grids ("AI Slop Bento"):** Never create generic 3×2 or 2×2 grids of rounded cards with giant colored circular icon badges above 3-line marketing bullets. Use editorial 2-column prose (`01_interp_hero_and_intro.png`), Before/After architectural comparisons (`18_memory_multiagent_before_after.png`), or data-backed figures.
4. **No Emojis or Clip Art:** Never use Unicode emojis (`🚀`, `✨`, `💡`, `✅`, `❌`) in titles, bullets, diagrams, or tables. Use monochrome thin-stroke vector glyphs (`1 pt` stroke) or plain typographic markers.
5. **No Pure `#000000` on Pure `#FFFFFF` Full-Slide Contrast:** Always use the warm ivory `#FAF9F5` canvas and charcoal `#141413` ink (reserve `#FFFFFF` strictly for nested sub-cards inside `#F5F4ED` / `#E8E6DC` mats).
6. **No Cluttered Chart Chrome:** No 3D charts, no top/right axis spines, no vertical gridlines, no rotated 45° X-axis labels (shorten labels or use horizontal bars instead), no boxed floating legends when direct inline labels fit, and no rainbow/jet colormaps.
7. **No Microscopic Slide Text:** Never place `< 18 pt` body prose or `< 14 pt` diagram/chart labels on a `13.333" × 7.5"` slide. If a diagram cannot fit at `≥ 14 pt`, split it into a progressive-disclosure sequence (mirroring `15_memory_hierarchy_diagram.png`).
8. **No Wall-of-Text Slides:** Never exceed 30% text-box coverage without visual breathing room; enforce the **≥ 30% open whitespace** rule on every slide.

---

## 7. Reference Screenshot Inventory

All 18 reference captures are verified in `presentation/refs/screenshots/`:

| File | Source Page | Key Visual Patterns Documented |
| :--- | :--- | :--- |
| [`01_interp_hero_and_intro.png`](refs/screenshots/01_interp_hero_and_intro.png) | `/research/team/interpretability` | Mixed bold-sans + serif H1, pill navbar, 12-col editorial intro, `#DEDCD1` hairlines |
| [`02_interp_carousel.png`](refs/screenshots/02_interp_carousel.png) | `/research/team/interpretability` | 4-col/8-col split carousel, uppercase mono counter (`01 / 03`), 3-dot metadata pill |
| [`03_eng_hero_and_carousel.png`](refs/screenshots/03_eng_hero_and_carousel.png) | `/engineering` | Engineering hero badge + geometric grid artwork framing |
| [`04_eng_filter_and_grid.png`](refs/screenshots/04_eng_filter_and_grid.png) | `/engineering` | Uppercase mono kicker bar (`30 · ARTICLES`), 4-column card grid, `4px` media radius |
| [`05_nla_hero.png`](refs/screenshots/05_nla_hero.png) | `/research/natural-language-autoencoders` | Research article centered hero, bold-sans + serif subtitle, primary `#141413` pill CTA |
| [`06_nla_architecture_diagram.png`](refs/screenshots/06_nla_architecture_diagram.png) | `/research/natural-language-autoencoders` | Trapezoid encoder/decoder blocks, dashed callout container, bottom equation arc |
| [`07_nla_annotated_transcript.png`](refs/screenshots/07_nla_annotated_transcript.png) | `/research/natural-language-autoencoders` | Nested rounded cards, token highlight pill, orthogonal 90° elbow callout arrows |
| [`08_nla_grouped_bar_chart.png`](refs/screenshots/08_nla_grouped_bar_chart.png) | `/research/natural-language-autoencoders` | Despined grouped bar chart, `#C6613F` title, thin capped error bars, direct value labels |
| [`09_nla_auditing_bar_chart.png`](refs/screenshots/09_nla_auditing_bar_chart.png) | `/research/natural-language-autoencoders` | Multi-group bar chart with fraction labels (`12/100`) and neutral baseline contrast |
| [`10_elec_hero.png`](refs/screenshots/10_elec_hero.png) | `/research/claude-electronics-design` | Research hero title + split editorial photography framing |
| [`11_elec_scatter_pareto.png`](refs/screenshots/11_elec_scatter_pareto.png) | `/research/claude-electronics-design` | Despined Pareto scatter plot, horizontal-only gridlines, direct labels, bottom footnote |
| [`12_elec_pipeline_diagram.png`](refs/screenshots/12_elec_pipeline_diagram.png) | `/research/claude-electronics-design` | Multi-stage neutral `#E8E6DC` pipeline cards linked by hairline orthogonal connectors |
| [`13_elec_pcb_layers_tabs.png`](refs/screenshots/13_elec_pcb_layers_tabs.png) | `/research/claude-electronics-design` | Active `#141413` segmented tab pill, `FIGURE N` 2-column caption layout, vector legend |
| [`14_memory_hero.png`](refs/screenshots/14_memory_hero.png) | `/research/components-of-agent-memory` | Centered sans H1, flat geometric hero illustration, 3-column hairline metadata strip |
| [`15_memory_hierarchy_diagram.png`](refs/screenshots/15_memory_hierarchy_diagram.png) | `/research/components-of-agent-memory` | `#E8E6DC` outer mat, `#F6E9E2` 12% clay container, orthogonal arrows, monochrome micro-icons |
| [`16_memory_hatched_bar_and_line.png`](refs/screenshots/16_memory_hatched_bar_and_line.png) | `/research/components-of-agent-memory` | Hatched vs. solid bars, dashed vs. solid lines, direct inline right-edge labels |
| [`17_memory_ablation_charts.png`](refs/screenshots/17_memory_ablation_charts.png) | `/research/components-of-agent-memory` | Dashed horizontal benchmark lines + negative-delta ablation bar chart |
| [`18_memory_multiagent_before_after.png`](refs/screenshots/18_memory_multiagent_before_after.png) | `/research/components-of-agent-memory` | Before/After side-by-side fan-in/fan-out diagram, mono filenames, red vs. clay KPI banners |
