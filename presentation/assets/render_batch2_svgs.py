"""
render_batch2_svgs.py — Standalone SVG architecture diagram for Slide 10
(H-JEPA tiga tingkat: pelatihan offline + eksekusi kalang tertutup Hiwonder JetAuto).
"""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from assets.render_architecture_svg import render_svg_to_png


HJEP_ARCH_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 432" width="2400" height="864">
  <defs>
    <marker id="arr-gray" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#87867F" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="arr-pine" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#1E5244" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="arr-ochre" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#C7823B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <style>
      .tb { font-family: Arial, sans-serif; font-weight: 700; fill: #141413; }
      .ts { font-family: Arial, sans-serif; font-weight: 400; fill: #5E5D59; }
      .tm { font-family: Consolas, monospace; fill: #5E5D59; }
      .tp { font-family: Arial, sans-serif; font-weight: 700; fill: #1E5244; }
    </style>
  </defs>

  <rect x="0" y="0" width="1200" height="432" rx="14" fill="#E8E6DC"/>
  <rect x="18" y="18" width="1164" height="396" rx="10" fill="#FAF9F5" stroke="#DEDCD1" stroke-width="1.2"/>

  <!-- STAGE 1: INPUT & ENCODER -->
  <rect x="42" y="42" width="248" height="292" rx="12" fill="#F5F4ED" stroke="#C2C0B6" stroke-width="1.3"/>
  <text x="60" y="70" class="tm" font-size="14" letter-spacing="1.0">01 · MASUKAN FPV</text>
  <line x1="60" y1="81" x2="272" y2="81" stroke="#DEDCD1" stroke-width="1"/>

  <rect x="60" y="98" width="212" height="58" rx="8" fill="#FFFFFF" stroke="#C2C0B6" stroke-width="1.2"/>
  <text x="166" y="124" text-anchor="middle" class="tb" font-size="16.5">Citra Kamera Depan</text>
  <text x="166" y="144" text-anchor="middle" class="ts" font-size="13.5">128 × 128 · RGB FPV</text>

  <rect x="60" y="170" width="212" height="58" rx="8" fill="#FFFFFF" stroke="#C2C0B6" stroke-width="1.2"/>
  <text x="166" y="196" text-anchor="middle" class="tb" font-size="16.5">Citra Tujuan (Goal)</text>
  <text x="166" y="216" text-anchor="middle" class="ts" font-size="13.5">Zero-shot tanpa peta</text>

  <rect x="60" y="252" width="212" height="62" rx="8" fill="#E8E6DC" stroke="#87867F" stroke-width="1.2"/>
  <text x="166" y="279" text-anchor="middle" class="tb" font-size="16.5">Encoder ViT-Tiny/16</text>
  <text x="166" y="300" text-anchor="middle" class="ts" font-size="13">EMA target · SIGReg + IDM</text>

  <path d="M 166 228 L 166 248" fill="none" stroke="#87867F" stroke-width="1.5" marker-end="url(#arr-gray)"/>

  <!-- STAGE 2: H-JEPA 3-LEVEL HIERARCHY (12% Deep Pine Highlight) -->
  <rect x="332" y="42" width="486" height="292" rx="12" fill="#E1E8E3" stroke="#2B6E5C" stroke-width="1.6"/>
  <text x="354" y="70" class="tm" font-size="14" letter-spacing="1.0" style="fill:#1E5244;font-weight:700;">02 · H-JEPA TIGA TINGKAT (L = 3, MULTI-RATE)</text>
  <line x1="354" y1="81" x2="796" y2="81" stroke="#2B6E5C" stroke-opacity="0.32" stroke-width="1"/>

  <!-- L3 Top Level -->
  <rect x="356" y="98" width="438" height="58" rx="8" fill="#FFFFFF" stroke="#1E5244" stroke-width="1.4" stroke-dasharray="6,4"/>
  <text x="376" y="124" class="tp" font-size="16">L3 · Abstraksi Rute Global</text>
  <text x="376" y="144" class="ts" font-size="13">Stride kasar · memandu jalur di balik tikungan buta</text>
  <text x="776" y="132" text-anchor="end" class="tm" font-size="13" style="fill:#1E5244;font-weight:700;">~1 Hz</text>

  <!-- L2 Mid Level -->
  <rect x="356" y="176" width="438" height="58" rx="8" fill="#FFFFFF" stroke="#2B6E5C" stroke-width="1.3"/>
  <text x="376" y="202" class="tb" font-size="16">L2 · Sub-tujuan Menengah</text>
  <text x="376" y="222" class="ts" font-size="13">Prediktor kondisional aksi · penyelarasan horizon</text>
  <text x="776" y="210" text-anchor="end" class="tm" font-size="13" style="fill:#466D8A;font-weight:700;">~3 Hz</text>

  <!-- L1 Base Level -->
  <rect x="356" y="254" width="438" height="60" rx="8" fill="#FFFFFF" stroke="#2B6E5C" stroke-width="1.3"/>
  <text x="376" y="280" class="tb" font-size="16">L1 · Dinamika Lokal Cepat</text>
  <text x="376" y="301" class="ts" font-size="13">Rollout laten cepat + readout IDM aksi</text>
  <text x="776" y="289" text-anchor="end" class="tm" font-size="13" style="fill:#1E5244;font-weight:700;">10 Hz</text>

  <!-- Vertical top-down arrows L3 -> L2 -> L1 -->
  <path d="M 575 156 L 575 172" fill="none" stroke="#1E5244" stroke-width="1.6" marker-end="url(#arr-pine)"/>
  <path d="M 575 234 L 575 250" fill="none" stroke="#1E5244" stroke-width="1.6" marker-end="url(#arr-pine)"/>

  <!-- STAGE 3: NMPC & JETAUTO EDGE EXECUTION -->
  <rect x="860" y="42" width="298" height="292" rx="12" fill="#F5F4ED" stroke="#C2C0B6" stroke-width="1.3"/>
  <text x="880" y="70" class="tm" font-size="14" letter-spacing="1.0">03 · KENDALI EDGE (ORIN)</text>
  <line x1="880" y1="81" x2="1138" y2="81" stroke="#DEDCD1" stroke-width="1"/>

  <rect x="880" y="98" width="258" height="64" rx="8" fill="#F4EBDF" stroke="#C7823B" stroke-width="1.4"/>
  <text x="1009" y="126" text-anchor="middle" class="tb" font-size="16">Residual Reuse (CWM)</text>
  <text x="1009" y="147" text-anchor="middle" class="ts" font-size="13">Koreksi gangguan persisten</text>

  <rect x="880" y="178" width="258" height="64" rx="8" fill="#FFFFFF" stroke="#466D8A" stroke-width="1.3"/>
  <text x="1009" y="206" text-anchor="middle" class="tb" font-size="16">NMPC Multi-Rate</text>
  <text x="1009" y="227" text-anchor="middle" class="ts" font-size="13">Warm-start · 2-DOF (v<tspan dy="3" font-size="10">x</tspan><tspan dy="-3">, ω</tspan><tspan dy="3" font-size="10">z</tspan><tspan dy="-3">)</tspan></text>

  <rect x="880" y="258" width="258" height="56" rx="8" fill="#E4E8E8" stroke="#466D8A" stroke-width="1.3"/>
  <text x="1009" y="283" text-anchor="middle" class="tb" font-size="16">Hiwonder JetAuto</text>
  <text x="1009" y="303" text-anchor="middle" class="ts" font-size="13">Jetson Orin Nano 8 GB · ROS 2</text>

  <path d="M 1009 162 L 1009 174" fill="none" stroke="#C7823B" stroke-width="1.5" marker-end="url(#arr-ochre)"/>
  <path d="M 1009 242 L 1009 254" fill="none" stroke="#87867F" stroke-width="1.5" marker-end="url(#arr-gray)"/>

  <!-- Inter-stage orthogonal connectors -->
  <path d="M 272 283 L 352 283" fill="none" stroke="#1E5244" stroke-width="1.8" marker-end="url(#arr-pine)"/>
  <path d="M 794 284 L 838 284 L 838 210 L 876 210" fill="none" stroke="#1E5244" stroke-width="1.8" stroke-linejoin="round" marker-end="url(#arr-pine)"/>

  <!-- Closed-loop feedback path along bottom -->
  <path d="M 1009 314 L 1009 374 L 166 374 L 166 318" fill="none" stroke="#87867F" stroke-width="1.4" stroke-dasharray="5,4" stroke-linejoin="round" marker-end="url(#arr-gray)"/>
  <rect x="422" y="355" width="356" height="36" rx="8" fill="#FAF9F5" stroke="#DEDCD1" stroke-width="1.1"/>
  <text x="600" y="378" text-anchor="middle" class="ts" font-size="13.5" style="fill:#30302E;">Umpan balik observasi kalang tertutup + deteksi residual r<tspan dy="3" font-size="10">t</tspan><tspan dy="-3"/></text>
</svg>
"""


def build_batch2_assets(out_dir: Path | None = None) -> dict[str, Path]:
    out = out_dir or (ROOT / "assets" / "t20")
    out.mkdir(parents=True, exist_ok=True)
    sp = out / "hjepa_arch.svg"
    pp = out / "hjepa_arch.png"
    sp.write_text(HJEP_ARCH_SVG.strip() + "\n", encoding="utf-8")
    render_svg_to_png(sp, pp, width=2400, height=864)
    return {"hjepa_arch": pp}
