"""
render_batch3_assets.py — Assets for Batch 3 (Slides 11, 14, 15):
  - Slide 11: Zoomed-in Persistence-Gated Residual Reuse SVG -> PNG
  - Slide 14: Quantitative bar chart (Hierarchy depth L=1,2,3 vs reference line) via plot_style.py
  - Slide 15: Multi-series open-loop drift curve (GRU H=1..12) via plot_style.py
"""

from __future__ import annotations

from pathlib import Path
import sys
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from assets.render_architecture_svg import render_svg_to_png
from plot_style import apply_style, style_axes, add_reference_line
from theme import HEX


RESIDUAL_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 420" width="1280" height="840">
  <defs>
    <marker id="ag" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#87867F" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="ap" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#1E5244" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="ao" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#C7823B" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <style>
      .tb { font-family: Arial, sans-serif; font-weight: 700; fill: #141413; }
      .ts { font-family: Arial, sans-serif; font-weight: 400; fill: #5E5D59; }
      .tm { font-family: Consolas, monospace; fill: #5E5D59; }
      .ti { font-family: Georgia, serif; font-style: italic; fill: #141413; }
    </style>
  </defs>

  <rect x="0" y="0" width="640" height="420" rx="14" fill="#E8E6DC"/>
  <rect x="16" y="16" width="608" height="388" rx="10" fill="#FAF9F5" stroke="#DEDCD1" stroke-width="1.2"/>

  <text x="38" y="48" class="tm" font-size="13.5" letter-spacing="1.0">MODUL · PERSISTENCE-GATED RESIDUAL REUSE</text>
  <line x1="38" y1="60" x2="602" y2="60" stroke="#DEDCD1" stroke-width="1"/>

  <!-- Top Row: Actual vs Predicted -->
  <rect x="44" y="84" width="166" height="68" rx="8" fill="#FFFFFF" stroke="#C2C0B6" stroke-width="1.3"/>
  <text x="127" y="114" text-anchor="middle" class="tb" font-size="15.5">Keadaan Aktual</text>
  <text x="127" y="136" text-anchor="middle" class="ti" font-size="17">z<tspan dy="3.5" font-size="12">t</tspan><tspan dy="-3.5"> (observasi)</tspan></text>

  <rect x="44" y="176" width="166" height="68" rx="8" fill="#FFFFFF" stroke="#C2C0B6" stroke-width="1.3"/>
  <text x="127" y="206" text-anchor="middle" class="tb" font-size="15.5">Prediksi Nominal</text>
  <text x="127" y="228" text-anchor="middle" class="ti" font-size="17">ẑ<tspan dy="3.5" font-size="12">t</tspan><tspan dy="-3.5"> = f</tspan><tspan dy="3.5" font-size="12">θ</tspan><tspan dy="-3.5">(z</tspan><tspan dy="3.5" font-size="12">t−1</tspan><tspan dy="-3.5">, a</tspan><tspan dy="3.5" font-size="12">t−1</tspan><tspan dy="-3.5">)</tspan></text>

  <!-- Residual Sum Node -->
  <circle cx="268" cy="162" r="24" fill="#F4EBDF" stroke="#C7823B" stroke-width="1.6"/>
  <text x="268" y="168" text-anchor="middle" class="tb" font-size="22" style="fill:#8C531B;">−</text>
  <text x="268" y="204" text-anchor="middle" class="tm" font-size="12.5" style="fill:#8C531B;">r<tspan dy="3" font-size="10">t</tspan><tspan dy="-3"> = z</tspan><tspan dy="3" font-size="10">t</tspan><tspan dy="-3"> − ẑ</tspan><tspan dy="3" font-size="10">t</tspan><tspan dy="-3"/></text>

  <path d="M 210 118 L 268 118 L 268 134" fill="none" stroke="#87867F" stroke-width="1.5" marker-end="url(#ag)"/>
  <path d="M 210 210 L 244 210 L 244 176" fill="none" stroke="#87867F" stroke-width="1.5" marker-end="url(#ag)"/>

  <!-- Persistence Gate Box (12% Deep Pine) -->
  <rect x="334" y="110" width="262" height="106" rx="10" fill="#E1E8E3" stroke="#2B6E5C" stroke-width="1.6"/>
  <text x="465" y="140" text-anchor="middle" class="tb" font-size="15.5" style="fill:#1E5244;">Gerbang Persistensi</text>
  <text x="465" y="167" text-anchor="middle" class="ti" font-size="16">cos(r<tspan dy="3" font-size="11">t</tspan><tspan dy="-3">, r</tspan><tspan dy="3" font-size="11">t−1</tspan><tspan dy="-3">) &gt; τ</tspan><tspan dy="3" font-size="11">c</tspan><tspan dy="-3">  &amp;  ‖r</tspan><tspan dy="3" font-size="11">t</tspan><tspan dy="-3">‖ &gt; τ</tspan><tspan dy="3" font-size="11">m</tspan><tspan dy="-3"/></text>
  <text x="465" y="196" text-anchor="middle" class="ts" font-size="12.5">Aktif hanya pada gangguan konsisten</text>

  <path d="M 292 162 L 330 162" fill="none" stroke="#C7823B" stroke-width="1.8" marker-end="url(#ao)"/>

  <!-- Bottom Branches: Normal vs Persistent Disturbance -->
  <rect x="44" y="294" width="256" height="80" rx="8" fill="#FFFFFF" stroke="#466D8A" stroke-width="1.3"/>
  <text x="172" y="324" text-anchor="middle" class="tb" font-size="14.5" style="fill:#466D8A;">Kondisi Normal (Gate = 0)</text>
  <text x="172" y="348" text-anchor="middle" class="ts" font-size="13">Derau acak disaring; rollout</text>
  <text x="172" y="365" text-anchor="middle" class="ts" font-size="13">nominal tetap bersih (g = 0)</text>

  <rect x="334" y="294" width="262" height="80" rx="8" fill="#EFE2DF" stroke="#9E3B3B" stroke-width="1.4"/>
  <text x="465" y="324" text-anchor="middle" class="tb" font-size="14.5" style="fill:#7D2A2A;">Gangguan Persisten (Gate = 1)</text>
  <text x="465" y="348" text-anchor="middle" class="ts" font-size="13">Injeksi koreksi EMA r̄<tspan dy="3" font-size="10">t</tspan><tspan dy="-3"> ke horizon</tspan></text>
  <text x="465" y="365" text-anchor="middle" class="ts" font-size="13">NMPC tanpa pelatihan ulang</text>

  <!-- Gate decision orthogonal connectors -->
  <path d="M 412 216 L 412 256 L 172 256 L 172 290" fill="none" stroke="#87867F" stroke-width="1.5" stroke-dasharray="5,3" marker-end="url(#ag)"/>
  <path d="M 518 216 L 518 290" fill="none" stroke="#1E5244" stroke-width="1.8" marker-end="url(#ap)"/>
  <text x="276" y="249" class="tm" font-size="11.5">g = 0</text>
  <text x="526" y="260" class="tm" font-size="11.5" style="fill:#1E5244;font-weight:700;">g = 1</text>
</svg>
"""


def build_batch3_assets(out_dir: Path | None = None) -> dict[str, Path]:
    out = out_dir or (ROOT / "assets" / "t20")
    out.mkdir(parents=True, exist_ok=True)
    res = {}

    # 1. Slide 11 SVG
    sp = out / "residual_reuse.svg"
    pp = out / "residual_reuse.png"
    sp.write_text(RESIDUAL_SVG.strip() + "\n", encoding="utf-8")
    render_svg_to_png(sp, pp, width=1280, height=840)
    res["residual"] = pp

    # 2. Slide 14 Bar Chart (Hierarchy depth L=1,2,3 — Lampiran C.2 / Gambar C.6 style)
    apply_style()
    fig, ax = plt.subplots(figsize=(7.5, 4.35), dpi=300)
    fig.patch.set_facecolor(HEX["ivory_canvas"])
    style_axes(ax, facecolor=HEX["ivory_canvas"], grid_axis="y", keep_left=False)

    labels = ["Datar\n(L = 1)", "Dua Tingkat\n(L = 2)", "H-JEPA\n(L = 3)"]
    cube_sr = [62, 74, 80]       # Illustrative/preliminary scaling style
    maze_sr = [36, 58, 76]       # Multi-cycle long-horizon task
    x = np.arange(len(labels))
    w = 0.34

    b1 = ax.bar(x - w/2, cube_sr, width=w, color=HEX["cloud_light"], edgecolor=HEX["ink_dim"],
                linewidth=0.85, hatch="///", label="Tugas pendek (Cube)", zorder=3)
    b2 = ax.bar(x + w/2, maze_sr, width=w, color=HEX["pine_primary"], edgecolor=HEX["chart_stroke"],
                linewidth=0.85, label="Long-horizon (AntMaze)", zorder=3)

    for bar, v in zip(b1, cube_sr):
        ax.text(bar.get_x() + bar.get_width()/2, v + 2.2, f"{v}%", ha="center", va="bottom",
                fontsize=12, color=HEX["ink_muted"],
                bbox=dict(facecolor=HEX["ivory_canvas"], edgecolor="none", pad=1.2), zorder=5)
    for bar, v in zip(b2, maze_sr):
        ax.text(bar.get_x() + bar.get_width()/2, v - 4.0, f"{v}%", ha="center", va="top",
                fontsize=12.5, fontweight="bold", color="#FFFFFF", zorder=5)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=12.5, color=HEX["ink_secondary"])
    ax.set_ylabel("Success Rate (%)", fontsize=13, color=HEX["ink_muted"], labelpad=8)
    ax.set_ylim(0, 108)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"], fontsize=12, color=HEX["ink_muted"])
    ax.set_xlim(-0.55, 2.62)

    ax.axhline(y=85.0, color=HEX["ochre_accent"], linestyle="--", linewidth=1.3, zorder=2)
    ax.text(-0.48, 87.2, "Acuan batas atas (85%)", ha="left", va="bottom", fontsize=11.5, fontweight="medium",
            color=HEX["ochre_accent"], bbox=dict(facecolor=HEX["ivory_canvas"], edgecolor="none", pad=1.2), zorder=4)
    ax.set_title("Pengaruh kedalaman hierarki (L) terhadap Success Rate", loc="left", fontsize=14, fontweight="bold", color=HEX["ink_primary"], pad=24)
    ax.legend(loc="upper left", bbox_to_anchor=(-0.01, 1.075), ncol=2, frameon=False, fontsize=11.5, handlelength=1.4, labelcolor=HEX["ink_secondary"])

    plt.tight_layout(pad=0.6)
    bar_out = out / "s14_depth_bar.png"
    fig.savefig(bar_out, dpi=300, facecolor=HEX["ivory_canvas"], pad_inches=0.08)
    plt.close(fig)
    res["s14_bar"] = bar_out

    # 3. Slide 15 Multi-Series Line / Drift Curve (Gambar C.3 style)
    apply_style()
    fig, ax = plt.subplots(figsize=(7.6, 4.35), dpi=300)
    fig.patch.set_facecolor(HEX["ivory_canvas"])
    style_axes(ax, facecolor=HEX["ivory_canvas"], grid_axis="y", keep_left=False)

    H = np.arange(1, 13)
    cos_gru = np.array([0.98, 0.94, 0.89, 0.83, 0.77, 0.71, 0.66, 0.61, 0.57, 0.53, 0.50, 0.48])
    cos_flat = np.array([0.98, 0.95, 0.91, 0.87, 0.83, 0.79, 0.75, 0.72, 0.69, 0.67, 0.65, 0.64])
    cos_hjepa = np.array([0.99, 0.97, 0.95, 0.93, 0.91, 0.89, 0.88, 0.86, 0.85, 0.84, 0.83, 0.82])

    ax.plot(H, cos_hjepa, color=HEX["pine_primary"], linewidth=2.4, marker="o", markersize=4.5, label="H-JEPA L3 (target)", zorder=4)
    ax.plot(H, cos_flat, color=HEX["slate_steel"], linewidth=2.0, linestyle="--", marker="s", markersize=4.0, label="Model datar", zorder=3)
    ax.plot(H, cos_gru, color=HEX["crimson_accent"], linewidth=2.1, linestyle="-", marker="^", markersize=4.2, label="GRU open-loop", zorder=3)

    # Direct inline right-edge labels (no boxed legend!)
    ax.text(12.25, cos_hjepa[-1], "H-JEPA L3\n0,82", va="center", ha="left", fontsize=11.5, fontweight="bold", color=HEX["pine_deep"])
    ax.text(12.25, cos_flat[-1], "Model datar\n0,64", va="center", ha="left", fontsize=11.5, color=HEX["slate_steel"])
    ax.text(12.25, cos_gru[-1], "GRU baseline\n0,48", va="center", ha="left", fontsize=11.5, fontweight="bold", color=HEX["crimson_accent"])

    # Horizontal threshold reference line
    ax.axhline(y=0.75, color=HEX["ochre_accent"], linestyle=":", linewidth=1.3, zorder=2)
    ax.text(1.05, 0.762, "Ambang stabilitas (0,75)", fontsize=11, color=HEX["ochre_accent"], va="bottom", ha="left",
            bbox=dict(facecolor=HEX["ivory_canvas"], edgecolor="none", pad=1.0))

    ax.set_xlim(0.7, 15.1)
    ax.set_ylim(0.35, 1.05)
    ax.set_xticks([1, 3, 6, 9, 12])
    ax.set_xticklabels(["1", "3", "6", "9", "12"], fontsize=12, color=HEX["ink_secondary"])
    ax.set_yticks([0.4, 0.6, 0.8, 1.0])
    ax.set_yticklabels(["0,4", "0,6", "0,8", "1,0"], fontsize=12, color=HEX["ink_muted"])
    ax.set_xlabel("Horizon rollout H (langkah pada 10 Hz)", fontsize=12.5, color=HEX["ink_muted"], labelpad=8)
    ax.set_ylabel("Cosine similarity laten", fontsize=12.5, color=HEX["ink_muted"], labelpad=8)
    ax.set_title("Stabilitas representasi lintas horizon rollout (ilustrasi + uji GRU)", loc="left", fontsize=13.5, fontweight="bold", color=HEX["ink_primary"], pad=16)

    plt.tight_layout(pad=0.6)
    line_out = out / "s15_drift_curve.png"
    fig.savefig(line_out, dpi=300, facecolor=HEX["ivory_canvas"], pad_inches=0.08)
    plt.close(fig)
    res["s15_line"] = line_out

    return res
