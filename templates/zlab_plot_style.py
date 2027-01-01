#!/usr/bin/env python3
"""ZLab Top-Conference Matplotlib Publication Template (CCF Paper Forge).

Features:
- Arial / Helvetica sans-serif with TrueType PDF embedding (pdf.fonttype = 42)
- Wide single-column aspect ratio (3.25 x 2.1 in, CVPR/ICLR/NeurIPS friendly)
- Font sizes matched to LaTeX caption scale (8–9.5 pt at 100% zoom)
- Clean manual round Y-ticks + subtle dashed background grid
- ZLab restrained palette (#1b76d2 blue, #dc8969 terracotta, #483e8c indigo)
- Vector PDF output with tight bounding box (no wasted whitespace)
"""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ZLab recommended palette
ZLAB_COLORS = {
    "blue": "#1b76d2",
    "terracotta": "#dc8969",
    "indigo": "#483e8c",
    "teal": "#2a9d8f",
    "slate": "#5c677d",
}


def apply_zlab_style(font: str = "Arial") -> None:
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": [font, "Helvetica", "DejaVu Sans"],
            "mathtext.fontset": "custom",
            "mathtext.rm": font,
            "mathtext.it": f"{font}:italic",
            "mathtext.bf": f"{font}:bold",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": "none",
            "axes.unicode_minus": False,
            "axes.linewidth": 0.8,
            "axes.edgecolor": "#222222",
            "xtick.color": "#111111",
            "ytick.color": "#111111",
            "text.color": "#111111",
        }
    )


def example_curve_plot(output_pdf: str = "example_curve.pdf") -> Path:
    apply_zlab_style()

    xs = [1, 2, 4, 8, 16, 32]
    ours = [62.0, 68.5, 73.8, 77.6, 80.1, 81.4]
    baseline = [55.2, 60.1, 65.0, 69.3, 73.0, 75.8]

    fig, ax = plt.subplots(figsize=(3.25, 2.1))
    pos = list(range(len(xs)))

    ax.plot(pos, ours, "-^", color=ZLAB_COLORS["blue"], lw=2.2, ms=6, label="Ours")
    ax.plot(pos, baseline, "-v", color=ZLAB_COLORS["terracotta"], lw=2.2, ms=6, label="Baseline")

    ax.set_xticks(pos, [str(v) for v in xs])
    ax.set_yticks([55, 60, 65, 70, 75, 80])  # Always set clean round manual ticks
    ax.tick_params(labelsize=8)
    ax.set_xlabel("Training compute (GPU days)", fontsize=9)
    ax.set_ylabel("Top-1 accuracy (%)", fontsize=9)
    ax.set_title("ImageNet-1K", fontsize=9.5)
    ax.grid(True, ls="--", lw=0.6, color="#b0b0b0", alpha=0.8)
    ax.legend(loc="lower right", fontsize=8, fancybox=True, framealpha=1.0, edgecolor="#d0d0d0")

    fig.tight_layout(pad=0.1)
    out = Path(output_pdf)
    fig.savefig(out, bbox_inches="tight", pad_inches=0.01)
    plt.close(fig)
    return out


if __name__ == "__main__":
    p = example_curve_plot()
    print(f"Saved vector PDF: {p.resolve()}")
