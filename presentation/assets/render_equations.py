"""
render_equations.py — Renders crisp publication-grade LaTeX-style equations
via Matplotlib mathtext (STIX serif) at 300 DPI matching each session's exact card fill.
"""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib as mpl

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "assets" / "cal3"


def _render_eq_png(
    out_path: Path,
    lines: list[tuple[str, float, str]],
    *,
    figsize: tuple[float, float],
    facecolor: str,
    ys: list[float] | None = None,
) -> Path:
    mpl.rcParams["mathtext.fontset"] = "stix"
    mpl.rcParams["font.family"] = "STIXGeneral"

    fig = plt.figure(figsize=figsize, dpi=300)
    fig.patch.set_facecolor(facecolor)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(facecolor)
    ax.axis("off")

    n = len(lines)
    if ys is None:
        if n == 1:
            ys = [0.50]
        elif n == 2:
            ys = [0.69, 0.28]
        elif n == 3:
            ys = [0.80, 0.51, 0.19]
        else:
            ys = [0.50] * n
    for (tex, fsize, color), y in zip(lines, ys):
        ax.text(0.5, y, tex, fontsize=fsize, color=color, ha="center", va="center")

    fig.savefig(out_path, dpi=300, facecolor=facecolor)
    plt.close(fig)
    return out_path


def build_equation_assets() -> dict[str, Path]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    res = {}

    # Session 2: Brian — Discrete-time LIF neuron + reset-by-subtraction & synaptic current
    # Larger, high-legibility sizing for seminar projectors with balanced margins
    res["eq_brian"] = _render_eq_png(
        OUT_DIR / "eq_brian_lif.png",
        [
            (
                r"$u_t^{-} = \beta u_{t-1} + I_t, \qquad s_t = H\!\left(u_t^{-} - v_{\mathrm{th}}\right), \qquad u_t = u_t^{-} - s_t v_{\mathrm{th}}$",
                23.5,
                "#15181E",
            ),
            (
                r"$I_t = \sum_j W_{ij}\, s_{j,t} \qquad \mathrm{dengan} \quad s_{j,t} \in \{0, 1\}$",
                21.0,
                "#1B4B80",
            ),
        ],
        figsize=(10.6, 1.90),
        facecolor="#F0F2F5",
        ys=[0.69, 0.27],
    )

    # Session 3: Karol — H-JEPA compositional encoding (split cleanly into 2 lines)
    # & teacher-forced prediction loss so long indices stay large and proportional
    res["eq_karol"] = _render_eq_png(
        OUT_DIR / "eq_karol_hjepa.png",
        [
            (
                r"$z_t^{(\ell)} = E^{(\ell)}\!\left(z_{t\cdot s_\ell :\, t\cdot s_\ell + w_\ell}^{(\ell-1)}\right)$",
                20.5,
                "#141413",
            ),
            (
                r"$a_t^{(\ell)} = A^{(\ell)}\!\left(a_{t\cdot s_\ell + w_\ell - 1 :\, (t+1)\cdot s_\ell + w_\ell - 1}^{(\ell-1)}\right)$",
                20.5,
                "#141413",
            ),
            (
                r"$\mathcal{L}_{\mathrm{pred}}^{(\ell)} = \frac{1}{c_\ell}\sum_{\tau=1}^{c_\ell} \left\|\, F^{(\ell)}\!\left(z_{<\tau}^{(\ell)},\, a_{<\tau}^{(\ell)}\right) - z_{\tau+1}^{(\ell)} \,\right\|_2^2$",
                21.0,
                "#1E5244",
            ),
        ],
        figsize=(10.6, 2.35),
        facecolor="#F5F4ED",
        ys=[0.81, 0.53, 0.19],
    )
    return res


if __name__ == "__main__":
    for k, p in build_equation_assets().items():
        print(f"Generated {k}: {p} ({p.stat().st_size:,} bytes)")
