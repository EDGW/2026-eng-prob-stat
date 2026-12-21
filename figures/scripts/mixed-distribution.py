# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib"]
# ///
"""Plot the CDF and the continuous and discrete parts of the mixed law."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[2]
SVG_DIR = ROOT / "notes/figures"
PDF_DIR = ROOT / "figures/pdf"

BLUE = "#2563a6"
ORANGE = "#a85219"
AXIS = "#667085"
INK = "#202939"
THIRD = 1 / 3
LEFT, RIGHT = -0.5, 3.5


def format_axes(ax, label, ticks, tick_labels):
    ax.set(xlim=(LEFT, RIGHT), ylabel=label)
    ax.set_xticks([0, 1, 2, 3])
    ax.set_yticks(ticks, tick_labels)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color(AXIS)
    ax.tick_params(color=AXIS, labelcolor=INK)


def save(fig, name):
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(SVG_DIR / f"{name}.svg", facecolor="white",
                metadata={"Date": None})
    fig.savefig(PDF_DIR / f"{name}.pdf", facecolor="white",
                metadata={"CreationDate": None})
    plt.close(fig)


def cdf():
    fig, ax = plt.subplots(figsize=(5.6, 2.65), layout="constrained")
    format_axes(ax, r"$F_Y(y)$", [0, THIRD, 2 * THIRD, 1],
                ["0", r"$\frac{1}{3}$", r"$\frac{2}{3}$", "1"])
    ax.set(ylim=(-0.08, 1.10), xlabel=r"$y$")
    for xs, ys in [([LEFT, 0], [0, 0]),
                   ([0, 1, 2, 3], [THIRD, THIRD, 2 * THIRD, 2 * THIRD]),
                   ([3, RIGHT], [1, 1])]:
        ax.plot(xs, ys, color=BLUE, lw=2.2)
    for ys, face in [([0, 2 * THIRD], "white"), ([THIRD, 1], BLUE)]:
        ax.scatter([0, 3], ys, s=42, facecolors=face, edgecolors=BLUE,
                   linewidths=1.4, zorder=3)
    save(fig, "mixed-cdf")


def density_and_mass():
    fig, (density, mass) = plt.subplots(2, 1, sharex=True, figsize=(5.6, 3.1),
                                        layout="constrained")
    for ax, label in [(density, r"$f_{Y,\mathrm{ac}}(y)$"), (mass, r"$P(Y=y)$")]:
        format_axes(ax, label, [0, THIRD], ["0", r"$\frac{1}{3}$"])
        ax.set_ylim(-0.05, 0.44)
    fig.align_ylabels()

    density.fill_between([1, 2], THIRD, color=BLUE, alpha=0.15)
    for xs, level in [([LEFT, 1], 0), ([1, 2], THIRD), ([2, RIGHT], 0)]:
        density.plot(xs, [level, level], color=BLUE, lw=2.2)
    density.scatter([0, 3], [0, 0], s=42, facecolors="white",
                    edgecolors=BLUE, linewidths=1.4, zorder=3)

    mass.axhline(0, color=AXIS, lw=0.8)
    mass.vlines([0, 3], 0, THIRD, color=ORANGE, lw=2.2)
    mass.scatter([0, 3], [THIRD, THIRD], s=42, color=ORANGE, zorder=3)
    mass.set_xlabel(r"$y$")
    save(fig, "mixed-density")


if __name__ == "__main__":
    plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 14,
                         "mathtext.fontset": "dejavuserif", "axes.labelcolor": INK,
                         "svg.hashsalt": "mixed-distribution"})
    cdf()
    density_and_mass()
