"""
plot_style.py — Shared Matplotlib rcParams and helpers matching the locked
Deep Pine & Warm Ochre + Oxblood Crimson & Slate Steel design system.
"""

from __future__ import annotations

from pathlib import Path
from typing import Sequence

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

from theme import HEX, CHART_PALETTE


PRESENTATION_MPL_RC = {
    "figure.facecolor": HEX["ivory_canvas"],
    "axes.facecolor": HEX["ivory_canvas"],
    "axes.edgecolor": HEX["border_strong"],
    "axes.linewidth": 0.9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "grid.color": HEX["border_hairline"],
    "grid.linewidth": 0.8,
    "grid.linestyle": "-",
    "axes.axisbelow": True,
    "font.family": "sans-serif",
    "font.sans-serif": ["Inter", "Arial", "DejaVu Sans"],
    "font.size": 14,              # Hard floor: >= 14pt on slide
    "axes.titlesize": 16,
    "axes.titleweight": "bold",
    "axes.titlecolor": HEX["ink_primary"],
    "axes.labelsize": 14,
    "axes.labelcolor": HEX["ink_muted"],
    "xtick.labelsize": 14,
    "ytick.labelsize": 14,
    "xtick.color": HEX["ink_muted"],
    "ytick.color": HEX["ink_muted"],
    "xtick.major.size": 0,
    "ytick.major.size": 0,
    "xtick.major.pad": 8,
    "ytick.major.pad": 8,
    "legend.frameon": False,
    "savefig.dpi": 300,
    "savefig.facecolor": HEX["ivory_canvas"],
}


def apply_style() -> None:
    """Apply the locked presentation Matplotlib theme globally."""
    mpl.rcParams.update(PRESENTATION_MPL_RC)


def despine(ax: plt.Axes, keep_left: bool = False, keep_bottom: bool = True) -> None:
    """Remove top/right (and optionally left/bottom) spines cleanly."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(keep_left)
    ax.spines["bottom"].set_visible(keep_bottom)
    if keep_bottom:
        ax.spines["bottom"].set_color(HEX["border_strong"])
        ax.spines["bottom"].set_linewidth(0.9)
    if keep_left:
        ax.spines["left"].set_color(HEX["border_strong"])
        ax.spines["left"].set_linewidth(0.9)


def style_axes(
    ax: plt.Axes,
    *,
    facecolor: str = HEX["ivory_canvas"],
    grid_axis: str = "y",
    keep_left: bool = False,
) -> None:
    """Standardize axis background, despining, and horizontal-only faint gridlines."""
    ax.set_facecolor(facecolor)
    despine(ax, keep_left=keep_left, keep_bottom=True)
    ax.grid(True, axis=grid_axis, color=HEX["border_hairline"], linewidth=0.8, zorder=0)
    if grid_axis == "y":
        ax.xaxis.grid(False)
    ax.set_axisbelow(True)


def add_reference_line(
    ax: plt.Axes,
    y: float,
    label: str,
    *,
    x_pos: float | None = None,
    color: str = HEX["ochre_accent"],
    linestyle: str = "--",
    linewidth: float = 1.3,
) -> None:
    """Draw a dashed horizontal reference benchmark with a direct inline label."""
    ax.axhline(y=y, color=color, linestyle=linestyle, linewidth=linewidth, zorder=2)
    xlim = ax.get_xlim()
    tx = xlim[1] - 0.02 * (xlim[1] - xlim[0]) if x_pos is None else x_pos
    ax.text(
        tx,
        y + 0.022 * (ax.get_ylim()[1] - ax.get_ylim()[0]),
        label,
        ha="right",
        va="bottom",
        fontsize=12,
        color=color,
        fontweight="medium",
        bbox=dict(facecolor=HEX["ivory_canvas"], edgecolor="none", pad=1.4),
        zorder=4,
    )


def draw_comparison_bar_chart(
    output_path: str | Path,
    *,
    categories: Sequence[str],
    baseline_vals: Sequence[float],
    baseline_errs: Sequence[float],
    proposed_vals: Sequence[float],
    proposed_errs: Sequence[float],
    ylabel: str,
    title: str,
    reference_value: float | None = None,
    reference_label: str = "",
    baseline_label: str = "Stateless baseline",
    proposed_label: str = "Memory-augmented (Ours)",
    y_max: float = 108.0,
    figsize: tuple[float, float] = (7.6, 4.45),
    value_fmt: str = "{:.0f}%",
) -> Path:
    """
    Create a publication-grade grouped bar chart:
    - Baseline bars: muted neutral (#D1CFC5) with diagonal hatching
    - Proposed bars: Deep Pine accent (#2B6E5C) with crisp inside-top white labels
      (prevents any collision with horizontal reference lines like Human teleop 82%)
    - Reference benchmark: Warm Ochre dashed line (#C7823B)
    - Thin capped error bars (#3D3D3A)
    """
    apply_style()
    fig, ax = plt.subplots(figsize=figsize, dpi=300)
    fig.patch.set_facecolor(HEX["ivory_canvas"])
    style_axes(ax, facecolor=HEX["ivory_canvas"], grid_axis="y", keep_left=False)

    x = np.arange(len(categories))
    width = 0.34

    err_kw = dict(
        ecolor=HEX["chart_stroke"],
        elinewidth=1.0,
        capsize=3.5,
        capthick=1.0,
        zorder=4,
    )

    bars_base = ax.bar(
        x - width / 2,
        baseline_vals,
        width=width,
        yerr=baseline_errs,
        error_kw=err_kw,
        color=HEX["cloud_light"],
        edgecolor=HEX["ink_dim"],
        linewidth=0.85,
        hatch="///",
        label=baseline_label,
        zorder=3,
    )

    bars_prop = ax.bar(
        x + width / 2,
        proposed_vals,
        width=width,
        yerr=proposed_errs,
        error_kw=err_kw,
        color=CHART_PALETTE[0],  # #2B6E5C Deep Pine
        edgecolor=HEX["chart_stroke"],
        linewidth=0.85,
        label=proposed_label,
        zorder=3,
    )

    # Baseline labels cleanly above error bar caps (well below 82% reference line)
    for bar, val, err in zip(bars_base, baseline_vals, baseline_errs):
        cx = bar.get_x() + bar.get_width() / 2
        ax.text(
            cx,
            val + err + y_max * 0.022,
            value_fmt.format(val),
            ha="center",
            va="bottom",
            fontsize=12,
            color=HEX["ink_muted"],
            zorder=5,
        )

    # Proposed bar labels cleanly INSIDE the solid Deep Pine bar top (zero line collision)
    for bar, val, err in zip(bars_prop, proposed_vals, proposed_errs):
        cx = bar.get_x() + bar.get_width() / 2
        ax.text(
            cx,
            val - err - 3.0,
            value_fmt.format(val),
            ha="center",
            va="top",
            fontsize=12.5,
            fontweight="bold",
            color="#FFFFFF",
            zorder=5,
        )

    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=12.5, color=HEX["ink_secondary"])
    ax.set_ylabel(ylabel, fontsize=13, color=HEX["ink_muted"], labelpad=8)
    ax.set_ylim(0, y_max)
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.set_yticklabels(["0%", "20%", "40%", "60%", "80%", "100%"], fontsize=12, color=HEX["ink_muted"])
    ax.set_xlim(-0.55, len(categories) - 0.35)

    if reference_value is not None:
        add_reference_line(
            ax,
            y=reference_value,
            label=reference_label,
            x_pos=len(categories) - 0.38,
            color=HEX["ochre_accent"],
            linestyle="--",
            linewidth=1.35,
        )

    ax.set_title(
        title,
        loc="left",
        fontsize=14.5,
        fontweight="bold",
        color=HEX["ink_primary"],
        pad=26,
    )

    ax.legend(
        loc="upper left",
        bbox_to_anchor=(-0.01, 1.075),
        ncol=2,
        frameon=False,
        fontsize=12,
        handlelength=1.4,
        handleheight=0.9,
        columnspacing=1.6,
        labelcolor=HEX["ink_secondary"],
    )

    plt.tight_layout(pad=0.6)
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, facecolor=HEX["ivory_canvas"], pad_inches=0.08)
    plt.close(fig)
    return output_path
