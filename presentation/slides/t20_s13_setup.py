"""
t20_s13_setup.py — Slide 13: Pengaturan Eksperimen & Hardware/Simulation Stack.
Grid spesifikasi 2 kolom bersih dengan hairline borders (Simulasi MuJoCo DR vs JetAuto fisik).
"""

from __future__ import annotations

from pptx.util import Inches, Pt

import theme as T
from components import (
    add_hairline_card,
    add_hairline_rule,
    add_header,
    add_rich_paragraph,
    add_segmented_footer,
    add_textbox,
    set_slide_bg,
)


LEFT_SPECS = [
    ("Simulator & Fisika", "MuJoCo (digital twin JetAuto)"),
    ("Korpus Latih (Offline)", "20 tata letak acak + domain randomization"),
    ("Evaluasi Zero-Shot", "Koridor P asimetris held-out (E3–E4)"),
    ("Komputasi Pelatihan", "Google Colab A100 / L4 (BF16)"),
    ("Protokol Sensor", "Kamera depan 128 × 128 RGB FPV"),
]

RIGHT_SPECS = [
    ("Platform Robot", "Hiwonder JetAuto (2-DOF unicycle)"),
    ("Perangkat Edge", "NVIDIA Jetson Orin Nano 8 GB"),
    ("Middleware", "ROS 2 (node, topic, safety layer)"),
    ("Baseline Pembanding", "GC-ACT, flat LeWM+IDM, HWM+IDM, Nav2"),
    ("Batas Peran Tim", "Karol: H-JEPA/Orin · Brian: FPGA KR260"),
]


def _draw_spec_column(slide, box: T.Box, kicker: str, heading: str, accent_key: str, specs: list[tuple[str, str]]) -> None:
    add_hairline_card(slide, box, fill_key="ivory_card", border_key="border_hairline", border_pt=1.0, rounded=True, corner_radius=0.03)
    add_hairline_rule(slide, box.left, box.top, box.width, color_key=accent_key, height_pt=3.0)

    px = 0.26
    iw = box.width - 2 * px
    add_textbox(slide, T.Box(box.left + px, box.top + 0.22, iw, 0.24), kicker, font_key="mono", size_pt=12.5, bold=True, color_key=accent_key)
    add_textbox(slide, T.Box(box.left + px, box.top + 0.50, iw, 0.40), heading, font_key="sans", size_pt=19, bold=True, color_key="ink_primary")

    yc = box.top + 1.06
    row_step = 0.62
    for idx, (k, v) in enumerate(specs):
        add_hairline_rule(slide, box.left + px, yc - 0.08, iw, color_key="border_hairline", height_pt=0.8)
        add_textbox(slide, T.Box(box.left + px, yc + 0.02, 2.05, 0.46), k, font_key="sans", size_pt=13.5, bold=True, color_key="ink_muted", line_spacing=1.15)
        add_textbox(slide, T.Box(box.left + px + 2.10, yc + 0.02, iw - 2.10, 0.48), v, font_key="sans", size_pt=14.2, color_key="ink_primary", line_spacing=1.18)
        yc += row_step


def build(prs, *, slide_num: int = 13, total_slides: int = 20):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, T.HEX["ivory_canvas"])

    add_header(
        slide,
        kicker="04 · Pengaturan Eksperimen (E1–E6)",
        title="Validasi bertahap dari digital twin MuJoCo ke robot fisik JetAuto",
        title_size_pt=25,
        title_height_in=0.52,
        rule_y_in=1.32,
    )

    lbox = T.grid_box(1, 6, 1.66, 4.32)
    rbox = T.grid_box(7, 12, 1.66, 4.32)

    _draw_spec_column(slide, lbox, "SIMULASI & PELATIHAN", "Lingkungan Digital Twin", "slate_steel", LEFT_SPECS)
    _draw_spec_column(slide, rbox, "PLATFORM FISIK & TIM", "Perangkat Uji Edge", "pine_primary", RIGHT_SPECS)

    # Bottom concise stage bar E1 -> E6
    eb = T.grid_box(1, 12, 6.12, 0.34)
    add_textbox(
        slide, eb,
        "Tahap:  E1 Rekonstruksi/IDM  →  E2 Probe Pose  →  E3 MuJoCo Held-Out  →  E4 Fisik  →  E5 Dinamis  →  E6 Profiling Orin",
        font_key="mono", size_pt=11.0, color_key="ink_muted",
    )

    add_segmented_footer(
        slide,
        slide_num,
        total_slides,
        source_text="Sumber: Tabel III.2, Gambar B.1, dan Gambar C.1 Proposal Tugas Akhir (13523093).",
    )
    return slide
