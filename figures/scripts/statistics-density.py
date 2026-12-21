# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib", "numpy"]
# ///
"""Plot the chi-square and Student t densities for the probability notes."""
from math import exp, lgamma, log, pi
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[2]
SVG_DIR = ROOT / "notes/figures"
PDF_DIR = ROOT / "figures/pdf"
BLUE = "#2563a6"
RED = "#a33a3a"
GREEN = "#267454"
INK = "#202939"
AXIS = "#667085"


def axes(xlim, ylim, xlabel):
    fig, ax = plt.subplots(figsize=(5.6, 2.65), layout="constrained")
    ax.set(xlim=xlim, ylim=ylim, xlabel=xlabel, ylabel="$f$")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color(AXIS)
    ax.tick_params(color=AXIS, labelcolor=INK)
    return fig, ax


def save(fig, ax, name):
    SVG_DIR.mkdir(parents=True, exist_ok=True)
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    ax.legend(frameon=False, fontsize=11, loc="upper right")
    fig.savefig(SVG_DIR / f"{name}.svg", facecolor="white", metadata={"Date": None})
    fig.savefig(PDF_DIR / f"{name}.pdf", facecolor="white", metadata={"CreationDate": None})
    plt.close(fig)


def chi_square():
    fig, ax = axes((0, 50), (0, 0.43), "$x$")
    x = np.linspace(0.01, 50, 1000)
    for df, color in [(1, BLUE), (4, RED), (20, INK)]:
        shape = df / 2
        density = np.exp((shape - 1) * np.log(x) - x / 2 - shape * log(2) - lgamma(shape))
        ax.plot(x, density, color=color, lw=2, label=rf"$\chi^2({df})$")
    save(fig, ax, "chi-square-density")


def student_t():
    fig, ax = axes((-5, 5), (0, 0.43), "$t$")
    x = np.linspace(-5, 5, 1001)
    ax.plot(x, np.exp(-x**2 / 2) / np.sqrt(2 * pi), color=BLUE, lw=2, label="$N(0,1)$")
    for df, color in [(2, RED), (6, GREEN)]:
        scale = exp(lgamma((df + 1) / 2) - lgamma(df / 2) - log(df * pi) / 2)
        density = scale * (1 + x**2 / df) ** (-(df + 1) / 2)
        ax.plot(x, density, color=color, lw=2, label=rf"$t({df})$")
    save(fig, ax, "student-t-density")


if __name__ == "__main__":
    plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 12,
                         "mathtext.fontset": "dejavuserif", "axes.labelcolor": INK,
                         "svg.hashsalt": "statistics-density"})
    chi_square()
    student_t()
