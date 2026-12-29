"""
render_batch4_assets.py — Assets for Batch 4 (Slides 17 & 19):
  - Slide 17: 3 clean qualitative top-down rollout comparison SVG thumbnails (borderless gallery)
  - Slide 19: Minimalist Gantt chart (Sep 2026 - Jun 2027, Gambar IV.1) with milestone diamonds
"""

from __future__ import annotations

from pathlib import Path
import sys
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from assets.render_architecture_svg import render_svg_to_png
from theme import HEX


def _panel_svg(mode: str) -> str:
    if mode == "nav2":
        path = '<path d="M 54 190 L 54 68 L 154 68" fill="none" stroke="#9E3B3B" stroke-width="3.0" stroke-dasharray="6,4"/>'
        end = '<circle cx="156" cy="68" r="8" fill="#9E3B3B"/><text x="156" y="72" text-anchor="middle" font-family="Arial" font-size="11" font-weight="700" fill="#FFF">×</text>'
        badge = '<text x="160" y="218" text-anchor="middle" font-family="Consolas, monospace" font-size="11.5" fill="#9E3B3B">TERHENTI DI PENGHALANG</text>'
    elif mode == "flat":
        path = '<path d="M 54 190 L 54 110 C 66 66, 130 62, 138 118 C 144 156, 198 158, 206 122" fill="none" stroke="#C7823B" stroke-width="2.8"/>'
        end = '<circle cx="206" cy="122" r="6" fill="#C7823B"/>'
        badge = '<text x="160" y="218" text-anchor="middle" font-family="Consolas, monospace" font-size="11.5" fill="#8C531B">BERPUTAR / RUTE PANJANG</text>'
    else:
        path = '<path d="M 54 190 L 54 156 C 54 134, 70 130, 92 130 L 180 130 C 218 130, 232 142, 232 162 L 246 162" fill="none" stroke="#2B6E5C" stroke-width="3.2" stroke-linecap="round"/>'
        end = '<circle cx="246" cy="162" r="7" fill="#2B6E5C"/>'
        badge = '<text x="160" y="218" text-anchor="middle" font-family="Consolas, monospace" font-size="11.5" fill="#1E5244" font-weight="700">MENCAPAI TUJUAN (OPTIMAL)</text>'

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 240" width="960" height="720">
  <rect x="0" y="0" width="320" height="240" rx="10" fill="#F5F4ED" stroke="#DEDCD1" stroke-width="1.2"/>
  <path d="M 32 200 L 32 42 L 288 42 L 288 184 L 204 184 L 204 110 L 82 110 L 82 200 Z"
        fill="#FFFFFF" stroke="#B0AEA5" stroke-width="1.3"/>
  <rect x="162" y="44" width="26" height="64" rx="3" fill="#EFE2DF" stroke="#9E3B3B" stroke-width="1.2"/>
  <circle cx="54" cy="190" r="7" fill="#141413"/>
  <rect x="248" y="152" width="18" height="18" rx="3" fill="#C7823B"/>
  {path}
  {end}
  {badge}
</svg>"""


def build_batch4_assets(out_dir: Path | None = None) -> dict[str, Path]:
    out = out_dir or (ROOT / "assets" / "t20")
    out.mkdir(parents=True, exist_ok=True)
    res = {}

    for mode in ("nav2", "flat", "hjepa"):
        sp = out / f"qual_{mode}.svg"
        pp = out / f"qual_{mode}.png"
        sp.write_text(_panel_svg(mode), encoding="utf-8")
        render_svg_to_png(sp, pp, width=960, height=720)
        res[f"qual_{mode}"] = pp

    # Minimalist Gantt Chart (Gambar IV.1: Sep 2026 - Jun 2027)
    tasks = [
        ("Sidang Akhir & Naskah TA", 9.0, 1.0, HEX["ochre_accent"]),
        ("Evaluasi Fisik & Profiling Orin (E4–E6)", 7.2, 2.0, HEX["pine_primary"]),
        ("Integrasi ROS 2 & Residual Reuse", 5.8, 2.2, HEX["pine_primary"]),
        ("Evaluasi MuJoCo Held-Out (E3)", 4.6, 1.9, HEX["slate_steel"]),
        ("Pelatihan H-JEPA L=3 & Ablasi (E1–E2)", 3.0, 2.2, HEX["slate_steel"]),
        ("Digital Twin MuJoCo & Korpus DR", 1.8, 1.8, HEX["ink_dim"]),
        ("Kajian Pustaka & Proposal IF4091", 0.0, 3.2, HEX["ink_dim"]),
    ]

    months = ["Sep\n2026", "Okt", "Nov", "Des", "Jan\n2027", "Feb", "Mar", "Apr", "Mei", "Jun"]
    fig, ax = plt.subplots(figsize=(11.4, 4.15), dpi=300)
    fig.patch.set_facecolor(HEX["ivory_canvas"])
    ax.set_facecolor(HEX["ivory_canvas"])

    for i, (name, start, dur, col) in enumerate(tasks):
        ax.barh(i, dur, left=start, height=0.52, color=col, edgecolor=HEX["chart_stroke"], linewidth=0.6, alpha=0.92, zorder=3)

    # Milestone diamond markers
    milestones = [
        (3.2, 6, "Sempro\n(Des)"),
        (5.2, 4, "Model L=3\nsiap"),
        (6.5, 3, "Lulus E3\nMuJoCo"),
        (9.2, 1, "Lulus E4–E6\nFisik"),
        (10.0, 0, "Sidang"),
    ]
    for mx, my, mlbl in milestones:
        ax.scatter([mx], [my], marker="D", s=68, color=HEX["ochre_accent"], edgecolor=HEX["ink_primary"], linewidth=0.9, zorder=5)

    # Subtle vertical month guides
    for m in range(11):
        ax.axvline(m, color=HEX["border_hairline"], linewidth=0.75, zorder=1)
    # Current line (Dec 2026)
    ax.axvline(3.2, color=HEX["crimson_accent"], linestyle="--", linewidth=1.35, zorder=2)
    ax.text(3.25, 6.52, "Posisi saat ini (Des 2026)", fontsize=10.5, fontweight="bold", color=HEX["crimson_accent"], va="bottom")

    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels([t[0] for t in tasks], fontsize=12, color=HEX["ink_primary"])
    ax.set_xticks([i + 0.5 for i in range(10)])
    ax.set_xticklabels(months, fontsize=11.5, color=HEX["ink_muted"])
    ax.set_xlim(0, 10.2)
    ax.set_ylim(-0.6, 7.0)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(HEX["border_strong"])
    ax.tick_params(axis="both", length=0, pad=8)

    # Minimal inline legend
    legend_handles = [
        mpatches.Patch(color=HEX["ink_dim"], label="Fondasi / proposal"),
        mpatches.Patch(color=HEX["slate_steel"], label="Pelatihan & sim"),
        mpatches.Patch(color=HEX["pine_primary"], label="Integrasi & edge"),
        plt.Line2D([0], [0], marker="D", color="w", markerfacecolor=HEX["ochre_accent"], markeredgecolor=HEX["ink_primary"], markersize=7, label="Milestone utama"),
    ]
    ax.legend(handles=legend_handles, loc="upper right", bbox_to_anchor=(1.0, 1.07), ncol=4, frameon=False, fontsize=10.8, labelcolor=HEX["ink_secondary"])

    plt.tight_layout(pad=0.6)
    gantt_out = out / "s19_gantt.png"
    fig.savefig(gantt_out, dpi=300, facecolor=HEX["ivory_canvas"], pad_inches=0.06)
    plt.close(fig)
    res["gantt"] = gantt_out

    return res
