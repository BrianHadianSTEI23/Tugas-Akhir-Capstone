"""
build_deck_20.py — Modular assembler for the 20-slide Indonesian academic presentation
template (output/anthropic_academic_template_20.pptx).

Supports --max-slide N for staged batch verification (5, 10, 15, 20).
"""

from __future__ import annotations

import argparse
from pathlib import Path
from pptx import Presentation

import theme as T
from assets.render_batch1_svgs import build_batch1_assets
from assets.render_batch2_svgs import build_batch2_assets
from assets.render_batch3_assets import build_batch3_assets
from assets.render_batch4_assets import build_batch4_assets
from slides import (
    t20_s01_cover,
    t20_s02_divider,
    t20_s03_overview,
    t20_s04_motivation,
    t20_s05_bottleneck,
    t20_s06_taxonomy,
    t20_s07_gap_matrix,
    t20_s08_rqs,
    t20_s09_formulation,
    t20_s10_architecture,
    t20_s11_module_deepdive,
    t20_s12_loss,
    t20_s13_setup,
    t20_s14_bar_chart,
    t20_s15_line_chart,
    t20_s16_ablation,
    t20_s17_qualitative,
    t20_s18_limitations,
    t20_s19_timeline,
    t20_s20_closing,
)

ROOT = Path(__file__).resolve().parent
ASSETS_T20 = ROOT / "assets" / "t20"
OUTPUT_DIR = ROOT / "output"
OUTPUT_PPTX = OUTPUT_DIR / "anthropic_academic_template_20.pptx"


def build(max_slide: int = 20) -> Path:
    total = 20
    b1 = build_batch1_assets(ASSETS_T20)
    b2 = build_batch2_assets(ASSETS_T20) if max_slide >= 10 else {}
    b3 = build_batch3_assets(ASSETS_T20) if max_slide >= 11 else {}
    b4 = build_batch4_assets(ASSETS_T20) if max_slide >= 17 else {}

    prs = Presentation()
    prs.slide_width = T.SLIDE_WIDTH
    prs.slide_height = T.SLIDE_HEIGHT

    builders = [
        (1,  lambda: t20_s01_cover.build(prs, slide_num=1, total_slides=total)),
        (2,  lambda: t20_s02_divider.build(prs, slide_num=2, total_slides=total)),
        (3,  lambda: t20_s03_overview.build(prs, slide_num=3, total_slides=total)),
        (4,  lambda: t20_s04_motivation.build(prs, tension_png=b1["tension"], slide_num=4, total_slides=total)),
        (5,  lambda: t20_s05_bottleneck.build(prs, bottleneck_png=b1["bottleneck"], slide_num=5, total_slides=total)),
        (6,  lambda: t20_s06_taxonomy.build(prs, slide_num=6, total_slides=total)),
        (7,  lambda: t20_s07_gap_matrix.build(prs, slide_num=7, total_slides=total)),
        (8,  lambda: t20_s08_rqs.build(prs, slide_num=8, total_slides=total)),
        (9,  lambda: t20_s09_formulation.build(prs, slide_num=9, total_slides=total)),
        (10, lambda: t20_s10_architecture.build(prs, hjepa_arch_png=b2["hjepa_arch"], slide_num=10, total_slides=total)),
        (11, lambda: t20_s11_module_deepdive.build(prs, residual_png=b3["residual"], slide_num=11, total_slides=total)),
        (12, lambda: t20_s12_loss.build(prs, slide_num=12, total_slides=total)),
        (13, lambda: t20_s13_setup.build(prs, slide_num=13, total_slides=total)),
        (14, lambda: t20_s14_bar_chart.build(prs, bar_png=b3["s14_bar"], slide_num=14, total_slides=total)),
        (15, lambda: t20_s15_line_chart.build(prs, line_png=b3["s15_line"], slide_num=15, total_slides=total)),
        (16, lambda: t20_s16_ablation.build(prs, slide_num=16, total_slides=total)),
        (17, lambda: t20_s17_qualitative.build(prs, qual_pngs=b4, slide_num=17, total_slides=total)),
        (18, lambda: t20_s18_limitations.build(prs, slide_num=18, total_slides=total)),
        (19, lambda: t20_s19_timeline.build(prs, gantt_png=b4["gantt"], slide_num=19, total_slides=total)),
        (20, lambda: t20_s20_closing.build(prs, slide_num=20, total_slides=total)),
    ]

    built = 0
    for snum, fn in builders:
        if snum <= max_slide:
            fn()
            built += 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUTPUT_PPTX))
    print(f"Saved {OUTPUT_PPTX.name}: {built} slides ({OUTPUT_PPTX.stat().st_size:,} bytes)")
    return OUTPUT_PPTX


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-slide", type=int, default=20)
    args = ap.parse_args()
    build(max_slide=args.max_slide)
