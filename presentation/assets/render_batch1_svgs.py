"""
render_batch1_svgs.py — Standalone SVG assets for Batch 1 (Slides 04 & 05).
Locked palette: Deep Pine (#2B6E5C), Warm Ochre (#C7823B), Oxblood Crimson (#9E3B3B),
Slate Steel (#466D8A), warm ivory neutrals (#FAF9F5 / #F5F4ED / #E8E6DC).
"""

from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from assets.render_architecture_svg import render_svg_to_png


TENSION_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 440" width="1280" height="880">
  <defs>
    <marker id="arr-crim" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#9E3B3B" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="arr-pine" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#2B6E5C" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <style>
      .t-b { font-family: Arial, sans-serif; font-weight: 700; fill: #141413; }
      .t-m { font-family: Arial, sans-serif; font-weight: 400; fill: #5E5D59; }
      .t-mono { font-family: Consolas, monospace; fill: #5E5D59; }
      .t-cr { font-family: Arial, sans-serif; font-weight: 700; fill: #9E3B3B; }
      .t-pn { font-family: Arial, sans-serif; font-weight: 700; fill: #1E5244; }
    </style>
  </defs>

  <rect x="0" y="0" width="640" height="440" rx="14" fill="#E8E6DC"/>
  <rect x="16" y="16" width="608" height="408" rx="10" fill="#FAF9F5" stroke="#DEDCD1" stroke-width="1.2"/>

  <text x="36" y="48" class="t-mono" font-size="14" letter-spacing="1.1">DILEMA KORIDOR P (TIKUNGAN BUTA 90°)</text>
  <line x1="36" y1="60" x2="604" y2="60" stroke="#DEDCD1" stroke-width="1"/>

  <!-- Top Left: Corridor Wall Diagram -->
  <rect x="36" y="78" width="568" height="196" rx="10" fill="#F5F4ED" stroke="#C2C0B6" stroke-width="1.2"/>

  <!-- Corridor geometry (stylized top-down P-corridor blind turn) -->
  <path d="M 88 242 L 88 112 L 542 112 L 542 230 L 382 230 L 382 174 L 154 174 L 154 242 Z"
        fill="#FFFFFF" stroke="#87867F" stroke-width="1.4"/>

  <!-- Blocked shortcut obstacle (Crimson!) -->
  <rect x="268" y="114" width="38" height="58" rx="4" fill="#EFE2DF" stroke="#9E3B3B" stroke-width="1.5"/>
  <line x1="274" y1="120" x2="300" y2="166" stroke="#9E3B3B" stroke-width="1.2"/>
  <line x1="300" y1="120" x2="274" y2="166" stroke="#9E3B3B" stroke-width="1.2"/>
  <text x="287" y="102" text-anchor="middle" class="t-cr" font-size="12.5">Penghalang baru</text>

  <!-- Robot start marker -->
  <circle cx="121" cy="212" r="13" fill="#2B6E5C"/>
  <text x="121" y="217" text-anchor="middle" font-family="Arial" font-weight="700" font-size="12" fill="#FFFFFF">R</text>
  <text x="121" y="259" text-anchor="middle" class="t-m" font-size="12.5">Kamera FPV</text>

  <!-- Goal marker (hidden behind corner, well inside right wall) -->
  <rect x="412" y="190" width="22" height="22" rx="4" fill="#C7823B"/>
  <text x="423" y="206" text-anchor="middle" font-family="Arial" font-weight="700" font-size="12" fill="#FFFFFF">G</text>
  <text x="444" y="199" class="t-m" font-size="12">Tujuan (tak</text>
  <text x="444" y="214" class="t-m" font-size="12">terlihat)</text>

  <!-- Stale Nav2 path crashing into obstacle -->
  <path d="M 121 196 L 121 143 L 260 143" fill="none" stroke="#9E3B3B" stroke-width="2.2" stroke-dasharray="6,4" marker-end="url(#arr-crim)"/>
  <text x="195" y="135" text-anchor="middle" class="t-cr" font-size="12.5">Nav2 (peta usang)</text>

  <!-- Myopic local FOV cone -->
  <path d="M 121 199 L 178 160 L 178 190 Z" fill="#C7823B" fill-opacity="0.18" stroke="#C7823B" stroke-width="1"/>
  <text x="190" y="197" class="t-m" font-size="12" style="fill:#9E6024;">FOV lokal (myopic)</text>

  <!-- Bottom comparison tension cards -->
  <rect x="36" y="294" width="272" height="106" rx="10" fill="#EFE2DF" stroke="#9E3B3B" stroke-width="1.3"/>
  <text x="54" y="324" class="t-cr" font-size="15">Nav2 / Peta Statis</text>
  <text x="54" y="349" class="t-m" font-size="13.5">Terhenti saat jalur berubah</text>
  <text x="54" y="370" class="t-m" font-size="13.5">atau penghalang muncul</text>
  <text x="54" y="389" class="t-mono" font-size="12" style="fill:#7D2A2A;">Butuh peta global akurat</text>

  <rect x="332" y="294" width="272" height="106" rx="10" fill="#F4EBDF" stroke="#C7823B" stroke-width="1.3"/>
  <text x="350" y="324" font-family="Arial, sans-serif" font-weight="700" font-size="15" fill="#8C531B">DWA / IBVS Reaktif</text>
  <text x="350" y="349" class="t-m" font-size="13.5">Horizon &lt; 1 detik; gagal di</text>
  <text x="350" y="370" class="t-m" font-size="13.5">tikungan buta tanpa garis pandang</text>
  <text x="350" y="389" class="t-mono" font-size="12" style="fill:#8C531B;">Tanpa memori jangka panjang</text>
</svg>
"""


BOTTLENECK_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 405" width="1520" height="810">
  <defs>
    <marker id="a-gray" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#87867F" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="a-crim" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#9E3B3B" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <style>
      .b { font-family: Arial, sans-serif; font-weight: 700; fill: #141413; }
      .s { font-family: Arial, sans-serif; font-weight: 400; fill: #5E5D59; }
      .m { font-family: Consolas, monospace; fill: #5E5D59; }
      .c { font-family: Arial, sans-serif; font-weight: 700; fill: #9E3B3B; }
    </style>
  </defs>

  <rect x="0" y="0" width="760" height="405" rx="14" fill="#E8E6DC"/>
  <rect x="18" y="18" width="724" height="369" rx="10" fill="#FAF9F5" stroke="#DEDCD1" stroke-width="1.2"/>

  <!-- Left panel: Pixel Reconstruction Collapse (Conv-VAE) -->
  <rect x="38" y="42" width="328" height="320" rx="10" fill="#F5F4ED" stroke="#C2C0B6" stroke-width="1.2"/>
  <text x="56" y="70" class="m" font-size="13.5" letter-spacing="0.9">01 · REKONSTRUKSI PIKSEL (CONV-VAE)</text>
  <line x1="56" y1="80" x2="348" y2="80" stroke="#DEDCD1" stroke-width="1"/>

  <!-- Original crisp grid -->
  <rect x="56" y="98" width="128" height="86" rx="6" fill="#FFFFFF" stroke="#87867F" stroke-width="1.1"/>
  <rect x="68" y="110" width="46" height="62" rx="2" fill="#466D8A" fill-opacity="0.28" stroke="#466D8A" stroke-width="1"/>
  <rect x="122" y="110" width="50" height="62" rx="2" fill="#2B6E5C" fill-opacity="0.28" stroke="#2B6E5C" stroke-width="1"/>
  <text x="120" y="204" text-anchor="middle" class="s" font-size="13">Citra asli MuJoCo</text>

  <!-- Arrow -->
  <line x1="190" y1="141" x2="214" y2="141" stroke="#9E3B3B" stroke-width="1.8" marker-end="url(#a-crim)"/>

  <!-- Over-smoothed reconstruction -->
  <rect x="220" y="98" width="128" height="86" rx="6" fill="#EFE2DF" stroke="#9E3B3B" stroke-width="1.4" stroke-dasharray="5,3"/>
  <rect x="234" y="114" width="42" height="54" rx="14" fill="#87867F" fill-opacity="0.32"/>
  <rect x="284" y="114" width="48" height="54" rx="14" fill="#87867F" fill-opacity="0.26"/>
  <text x="284" y="204" text-anchor="middle" class="c" font-size="13">Over-smoothing</text>

  <!-- Metric strip -->
  <rect x="56" y="226" width="292" height="114" rx="8" fill="#FFFFFF" stroke="#DEDCD1" stroke-width="1"/>
  <text x="72" y="255" class="b" font-size="15">PSNR epoch ke-15: 22,71 dB</text>
  <text x="72" y="280" class="s" font-size="13.5">• Detail tepi &amp; sudut koridor kabur</text>
  <text x="72" y="302" class="s" font-size="13.5">• Fitur frekuensi tinggi mendominasi loss</text>
  <text x="72" y="324" class="c" font-size="13">→ Fungsi biaya datar (cost-geometry)</text>

  <!-- Right panel: GRU Open-Loop Drift Curve Schematic -->
  <rect x="394" y="42" width="328" height="320" rx="10" fill="#F5F4ED" stroke="#C2C0B6" stroke-width="1.2"/>
  <text x="412" y="70" class="m" font-size="13.5" letter-spacing="0.9">02 · DRIFT ROLLOUT OPEN-LOOP (GRU)</text>
  <line x1="412" y1="80" x2="704" y2="80" stroke="#DEDCD1" stroke-width="1"/>

  <!-- Mini clean despined axes -->
  <rect x="412" y="98" width="292" height="176" rx="8" fill="#FFFFFF" stroke="#DEDCD1" stroke-width="1"/>
  <line x1="450" y1="242" x2="684" y2="242" stroke="#C2C0B6" stroke-width="1.1"/>
  <line x1="450" y1="126" x2="450" y2="242" stroke="#C2C0B6" stroke-width="1.1"/>
  <!-- faint horizontal gridlines -->
  <line x1="450" y1="155" x2="684" y2="155" stroke="#EFECE5" stroke-width="0.9"/>
  <line x1="450" y1="184" x2="684" y2="184" stroke="#EFECE5" stroke-width="0.9"/>
  <line x1="450" y1="213" x2="684" y2="213" stroke="#EFECE5" stroke-width="0.9"/>

  <!-- Increasing MSE drift curve (Crimson) -->
  <path d="M 454 236 C 495 232, 540 212, 588 182 C 626 158, 658 140, 680 128"
        fill="none" stroke="#9E3B3B" stroke-width="2.4" stroke-linecap="round"/>
  <circle cx="680" cy="128" r="4" fill="#9E3B3B"/>
  <text x="674" y="121" text-anchor="end" class="c" font-size="12">MSE ↑</text>

  <!-- Decreasing cosine similarity curve (Slate Steel dashed) -->
  <path d="M 454 134 C 500 139, 548 162, 596 190 C 632 211, 658 224, 680 232"
        fill="none" stroke="#466D8A" stroke-width="2.0" stroke-dasharray="5,3"/>
  <text x="642" y="238" text-anchor="end" font-family="Arial, sans-serif" font-size="11.5" font-weight="700" fill="#466D8A">cosine ↓</text>

  <text x="454" y="260" class="m" font-size="11.5">H=1</text>
  <text x="562" y="260" text-anchor="middle" class="m" font-size="11.5">H=6</text>
  <text x="678" y="260" text-anchor="end" class="m" font-size="11.5">H=12 (10 Hz)</text>

  <rect x="412" y="286" width="292" height="54" rx="8" fill="#EFE2DF" stroke="#9E3B3B" stroke-width="1.2"/>
  <text x="428" y="309" class="c" font-size="13.5">Akar masalah: model datar &amp; piksel</text>
  <text x="428" y="328" class="s" font-size="12.5">gagal mempertahankan jarak tujuan jauh.</text>
</svg>
"""


def build_batch1_assets(out_dir: Path | None = None) -> dict[str, Path]:
    out = out_dir or (ROOT / "assets" / "t20")
    out.mkdir(parents=True, exist_ok=True)
    res = {}
    for key, svg_txt, w, h in [
        ("tension", TENSION_SVG, 1280, 880),
        ("bottleneck", BOTTLENECK_SVG, 1520, 810),
    ]:
        sp = out / f"{key}.svg"
        pp = out / f"{key}.png"
        sp.write_text(svg_txt.strip() + "\n", encoding="utf-8")
        render_svg_to_png(sp, pp, width=w, height=h)
        res[key] = pp
    return res


if __name__ == "__main__":
    paths = build_batch1_assets()
    for k, p in paths.items():
        print(f"Generated {k}: {p} ({p.stat().st_size:,} bytes)")
