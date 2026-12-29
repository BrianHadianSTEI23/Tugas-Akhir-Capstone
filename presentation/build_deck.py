"""
build_deck.py — Generates vector/chart assets and assembles output/calibration_4slides.pptx.
"""

from __future__ import annotations

from pathlib import Path
from pptx import Presentation

import theme as T
from plot_style import draw_comparison_bar_chart
from assets.render_architecture_svg import build_architecture_asset
from slides import slide_01_cover, slide_02_architecture, slide_03_chart, slide_04_matrix


ROOT = Path(__file__).resolve().parent
ASSETS_DIR = ROOT / "assets"
OUTPUT_DIR = ROOT / "output"
OUTPUT_PPTX = OUTPUT_DIR / "calibration_4slides.pptx"


def generate_assets() -> tuple[Path, Path]:
    """Generate standalone architecture SVG/PNG and Matplotlib comparison chart."""
    _, arch_png = build_architecture_asset(ASSETS_DIR)

    chart_png = draw_comparison_bar_chart(
        ASSETS_DIR / "eval_comparison_chart.png",
        categories=["Drawer\nSearch", "Nested\nSorting", "Tool\nHandover", "Multi-Step\nAssembly"],
        baseline_vals=[58, 41, 63, 46],
        baseline_errs=[5.2, 6.4, 4.9, 6.1],
        proposed_vals=[74, 63, 79, 64],
        proposed_errs=[3.1, 3.4, 2.8, 3.2],
        ylabel="Task success rate (%)",
        title="Success rate across 4 long-horizon tabletop tasks",
        reference_value=82.0,
        reference_label="Human teleop (82%)",
        y_max=108.0,
        figsize=(7.6, 4.45),
    )
    return arch_png, chart_png


def build_calibration_deck() -> Path:
    arch_png, chart_png = generate_assets()

    prs = Presentation()
    prs.slide_width = T.SLIDE_WIDTH
    prs.slide_height = T.SLIDE_HEIGHT

    total = 4
    slide_01_cover.build(prs, slide_num=1, total_slides=total)
    slide_02_architecture.build(prs, diagram_png=arch_png, slide_num=2, total_slides=total)
    slide_03_chart.build(prs, chart_png=chart_png, slide_num=3, total_slides=total)
    slide_04_matrix.build(prs, slide_num=4, total_slides=total)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PPTX))
    print(f"Saved PPTX: {OUTPUT_PPTX} ({OUTPUT_PPTX.stat().st_size:,} bytes)")
    return OUTPUT_PPTX


if __name__ == "__main__":
    build_calibration_deck()
