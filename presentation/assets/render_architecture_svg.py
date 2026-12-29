"""
render_architecture_svg.py — Generates the locked-palette standalone SVG architecture
diagram (Deep Pine & Warm Ochre + Slate Steel/Crimson semantics) with proper <tspan>
subscripts (qₜ, âₜ:ₜ₊₁₅, zₜ), then rasterizes it to high-DPI PNG.
"""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Tuple

import pymupdf


ARCHITECTURE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 450" width="2400" height="900">
  <defs>
    <!-- Crisp open stealth arrowheads -->
    <marker id="arrow-neutral" viewBox="0 0 10 10" refX="8.5" refY="5"
            markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#87867F" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <marker id="arrow-pine" viewBox="0 0 10 10" refX="8.5" refY="5"
            markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#1E5244" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    </marker>
    <style>
      .sans-title { font-family: Arial, Helvetica, sans-serif; font-weight: 700; fill: #141413; }
      .sans-sub   { font-family: Arial, Helvetica, sans-serif; font-weight: 400; fill: #5E5D59; }
      .sans-pine  { font-family: Arial, Helvetica, sans-serif; font-weight: 700; fill: #1E5244; }
      .mono-label { font-family: Consolas, 'Courier New', monospace; font-weight: 400; fill: #5E5D59; }
      .serif-eq   { font-family: Georgia, serif; fill: #141413; }
      .serif-it   { font-family: Georgia, serif; font-style: italic; fill: #141413; }
    </style>
  </defs>

  <!-- Level 1: Outer Stone Figure Mat (#E8E6DC) -->
  <rect x="0" y="0" width="1200" height="450" rx="14" ry="14" fill="#E8E6DC"/>

  <!-- Level 2: Inner Ivory Diagram Canvas (#FAF9F5) -->
  <rect x="20" y="20" width="1160" height="410" rx="10" ry="10" fill="#FAF9F5" stroke="#DEDCD1" stroke-width="1.2"/>

  <!-- ===================================================================== -->
  <!-- STAGE 1: PERCEPTION & ENCODING (Neutral Container)                    -->
  <!-- ===================================================================== -->
  <rect x="44" y="48" width="310" height="304" rx="12" ry="12" fill="#F5F4ED" stroke="#C2C0B6" stroke-width="1.4"/>
  <text x="64" y="80" class="mono-label" font-size="16" letter-spacing="1.2">01 · PERCEPTION</text>
  <line x1="64" y1="92" x2="334" y2="92" stroke="#DEDCD1" stroke-width="1.0"/>

  <!-- Input Node A: RGB-D Frames -->
  <rect x="64" y="110" width="270" height="62" rx="8" ry="8" fill="#FFFFFF" stroke="#C2C0B6" stroke-width="1.2"/>
  <text x="82" y="138" class="sans-title" font-size="18.5">RGB-D Frames</text>
  <text x="82" y="160" class="sans-sub" font-size="15">Wrist + overhead views</text>
  <g transform="translate(292, 128)" fill="none" stroke="#87867F" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
    <rect x="0" y="5" width="26" height="18" rx="3"/>
    <circle cx="13" cy="14" r="4.5"/>
    <path d="M 7 5 L 9.5 1.5 L 16.5 1.5 L 19 5"/>
  </g>

  <!-- Input Node B: State & Prompt (proper subscript q_t) -->
  <rect x="64" y="184" width="270" height="62" rx="8" ry="8" fill="#FFFFFF" stroke="#C2C0B6" stroke-width="1.2"/>
  <text x="82" y="212" class="sans-title" font-size="18.5">State &amp; Prompt</text>
  <text x="82" y="234" class="sans-sub" font-size="15">Joint pose <tspan font-style="italic">q</tspan><tspan dy="3.5" font-size="11.5" font-style="italic">t</tspan><tspan dy="-3.5"> &amp; goal text</tspan></text>
  <g transform="translate(295, 202)" fill="none" stroke="#87867F" stroke-width="1.5" stroke-linecap="round">
    <rect x="0" y="0" width="22" height="26" rx="2.5"/>
    <line x1="5" y1="8" x2="17" y2="8"/>
    <line x1="5" y1="13" x2="17" y2="13"/>
    <line x1="5" y1="18" x2="13" y2="18"/>
  </g>

  <!-- Encoder Box inside Stage 1 -->
  <rect x="64" y="270" width="270" height="62" rx="8" ry="8" fill="#E8E6DC" stroke="#87867F" stroke-width="1.3"/>
  <text x="199" y="298" text-anchor="middle" class="sans-title" font-size="19">Frozen VLM Encoder</text>
  <text x="199" y="320" text-anchor="middle" class="sans-sub" font-size="15">Multimodal token stream</text>

  <path d="M 199 246 L 199 266" fill="none" stroke="#87867F" stroke-width="1.5" marker-end="url(#arrow-neutral)"/>

  <!-- ===================================================================== -->
  <!-- STAGE 2: MEMORY & LATENT BELIEF (12% Deep Pine Highlight Container)   -->
  <!-- ===================================================================== -->
  <rect x="400" y="48" width="408" height="304" rx="12" ry="12" fill="#E1E8E3" stroke="#2B6E5C" stroke-width="1.6"/>
  <text x="424" y="80" class="mono-label" font-size="16" letter-spacing="1.2" style="fill:#1E5244;font-weight:700;">02 · MEMORY &amp; LATENT BELIEF</text>
  <line x1="424" y1="92" x2="784" y2="92" stroke="#2B6E5C" stroke-opacity="0.32" stroke-width="1.0"/>

  <!-- Episodic Scene Memory -->
  <rect x="424" y="110" width="360" height="72" rx="8" ry="8" fill="#FFFFFF" stroke="#2B6E5C" stroke-width="1.3"/>
  <text x="444" y="140" class="sans-title" font-size="19.5">Episodic Scene Memory</text>
  <text x="444" y="164" class="sans-sub" font-size="15.5">Object-relation scene graph</text>
  <g transform="translate(728, 128)" fill="none" stroke="#1E5244" stroke-width="1.5">
    <line x1="7" y1="7" x2="29" y2="7"/>
    <line x1="7" y1="7" x2="18" y2="27"/>
    <line x1="29" y1="7" x2="18" y2="27"/>
    <circle cx="7" cy="7" r="4" fill="#E1E8E3"/>
    <circle cx="29" cy="7" r="4" fill="#E1E8E3"/>
    <circle cx="18" cy="27" r="4" fill="#2B6E5C"/>
  </g>

  <!-- DASHED Latent State Bottleneck -->
  <rect x="424" y="218" width="360" height="114" rx="10" ry="10" fill="#FFFFFF" stroke="#1E5244" stroke-width="1.7" stroke-dasharray="7,5"/>
  <text x="604" y="248" text-anchor="middle" class="sans-pine" font-size="18.5">Latent Task-State Bottleneck</text>
  <text x="604" y="282" text-anchor="middle" class="serif-it" font-size="23">z<tspan dy="5" font-size="16">t</tspan><tspan dy="-5" class="serif-eq"> = f</tspan><tspan dy="5" font-size="16" class="serif-it">θ</tspan><tspan dy="-5" class="serif-eq">( e</tspan><tspan dy="5" font-size="16" class="serif-it">t</tspan><tspan dy="-5" class="serif-eq">, M</tspan><tspan dy="5" font-size="16" class="serif-it">t−1</tspan><tspan dy="-5" class="serif-eq"> )</tspan></text>
  <text x="604" y="313" text-anchor="middle" class="sans-sub" font-size="15">Updated each control tick · 10 Hz</text>

  <!-- Bidirectional orthogonal memory read/write arrows -->
  <path d="M 560 182 L 560 214" fill="none" stroke="#1E5244" stroke-width="1.5" marker-end="url(#arrow-pine)"/>
  <path d="M 648 218 L 648 186" fill="none" stroke="#1E5244" stroke-width="1.5" marker-end="url(#arrow-pine)"/>
  <text x="548" y="205" text-anchor="end" class="sans-sub" font-size="14" style="fill:#1E5244;">read</text>
  <text x="660" y="205" text-anchor="start" class="sans-sub" font-size="14" style="fill:#1E5244;">write</text>

  <!-- ===================================================================== -->
  <!-- STAGE 3: ACTION HEAD (Neutral + Warm Ochre Minor Output Highlight)    -->
  <!-- ===================================================================== -->
  <rect x="854" y="48" width="302" height="304" rx="12" ry="12" fill="#F5F4ED" stroke="#C2C0B6" stroke-width="1.4"/>
  <text x="876" y="80" class="mono-label" font-size="16" letter-spacing="1.2">03 · ACTION HEAD</text>
  <line x1="876" y1="92" x2="1134" y2="92" stroke="#DEDCD1" stroke-width="1.0"/>

  <!-- Policy Box -->
  <rect x="876" y="110" width="258" height="82" rx="8" ry="8" fill="#FFFFFF" stroke="#C2C0B6" stroke-width="1.2"/>
  <text x="1005" y="143" text-anchor="middle" class="sans-title" font-size="19.5">Diffusion Policy</text>
  <text x="1005" y="167" text-anchor="middle" class="sans-sub" font-size="15.5">16-step action chunking</text>

  <!-- Output Box (12% Warm Ochre tint, proper subscript â_t:t+15) -->
  <rect x="876" y="232" width="258" height="100" rx="8" ry="8" fill="#F4EBDF" stroke="#C7823B" stroke-width="1.4"/>
  <text x="1005" y="264" text-anchor="middle" class="sans-title" font-size="19">7-DoF Joint Targets</text>
  <text x="1005" y="289" text-anchor="middle" class="sans-sub" font-size="15.5">+ gripper width command</text>
  <text x="1005" y="314" text-anchor="middle" class="mono-label" font-size="15.5" style="fill:#30302E;">â<tspan dy="3.5" font-size="11.5">t:t+15</tspan><tspan dy="-3.5"> → robot</tspan></text>

  <path d="M 1005 192 L 1005 228" fill="none" stroke="#87867F" stroke-width="1.5" marker-end="url(#arrow-neutral)"/>

  <!-- ===================================================================== -->
  <!-- INTER-STAGE ORTHOGONAL ARROWS                                         -->
  <!-- ===================================================================== -->
  <path d="M 334 301 L 420 301" fill="none" stroke="#1E5244" stroke-width="1.8" marker-end="url(#arrow-pine)"/>
  <path d="M 784 275 L 830 275 L 830 151 L 872 151" fill="none" stroke="#1E5244" stroke-width="1.8" stroke-linejoin="round" marker-end="url(#arrow-pine)"/>

  <!-- ===================================================================== -->
  <!-- BOTTOM TRAINING OBJECTIVE BAND (Outside node boxes)                   -->
  <!-- ===================================================================== -->
  <path d="M 1005 332 L 1005 392 L 199 392 L 199 336" fill="none" stroke="#87867F" stroke-width="1.4" stroke-dasharray="5,4" stroke-linejoin="round" marker-end="url(#arrow-neutral)"/>
  <rect x="382" y="370" width="444" height="42" rx="8" ry="8" fill="#FAF9F5" stroke="#DEDCD1" stroke-width="1.1"/>
  <text x="604" y="398" text-anchor="middle" class="serif-eq" font-size="20">
    We minimize &#x2016;a<tspan dy="4" font-size="14">t</tspan><tspan dy="-4"> &#x2212; &#x00E2;</tspan><tspan dy="4" font-size="14">t</tspan><tspan dy="-4">&#x2016;</tspan><tspan dy="4" font-size="14">2</tspan><tspan dy="-4"> </tspan><tspan dy="-7" font-size="13">2</tspan><tspan dy="7"> + &#x03BB; · </tspan><tspan class="serif-it">L</tspan><tspan dy="4" font-size="14">mem</tspan>
  </text>
</svg>
"""


def _edge_available() -> str | None:
    for p in (
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ):
        if Path(p).exists():
            return p
    return None


def render_svg_to_png(svg_path: Path, png_path: Path, width: int = 2400, height: int = 900) -> Path:
    """
    Rasterize standalone SVG to high-DPI PNG.
    Prefers headless Chromium (exact font/dasharray/text-baseline parity),
    with PyMuPDF fallback.
    """
    browser = _edge_available()
    if browser:
        html_wrapper = svg_path.with_suffix(".render.html")
        svg_text = svg_path.read_text(encoding="utf-8")
        html_wrapper.write_text(
            f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body {{ margin: 0; padding: 0; background: #FAF9F5; overflow: hidden; }}
  svg {{ display: block; width: {width}px; height: {height}px; }}
</style>
</head>
<body>{svg_text}</body>
</html>""",
            encoding="utf-8",
        )
        try:
            cmd = [
                browser,
                "--headless=new",
                "--disable-gpu",
                "--hide-scrollbars",
                f"--window-size={width},{height}",
                f"--screenshot={png_path.resolve()}",
                html_wrapper.resolve().as_uri(),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            if res.returncode == 0 and png_path.exists() and png_path.stat().st_size > 10_000:
                return png_path
        finally:
            if html_wrapper.exists():
                html_wrapper.unlink()

    doc = pymupdf.open(str(svg_path))
    page = doc[0]
    zoom = width / page.rect.width
    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)
    pix.save(str(png_path))
    doc.close()
    return png_path


def build_architecture_asset(out_dir: str | Path) -> Tuple[Path, Path]:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    svg_path = out_dir / "system_architecture.svg"
    png_path = out_dir / "system_architecture.png"
    svg_path.write_text(ARCHITECTURE_SVG.strip() + "\n", encoding="utf-8")
    render_svg_to_png(svg_path, png_path, width=2400, height=900)
    return svg_path, png_path


if __name__ == "__main__":
    svg, png = build_architecture_asset(Path(__file__).resolve().parent)
    print(f"Generated: {svg} ({svg.stat().st_size} bytes)")
    print(f"Generated: {png} ({png.stat().st_size} bytes)")
