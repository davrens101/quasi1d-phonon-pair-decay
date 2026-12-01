"""Draw the model schematic and exact helicity envelopes used in main.tex."""
import math
import os
from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch


HERE = Path(__file__).resolve().parent
EPOCH = int((HERE.parent / "source-date-epoch.txt").read_text().strip())
BLUE = "#0072B2"
ORANGE = "#A64200"
INK = "#23303C"


def save_pdf(fig, name):
    date = datetime.fromtimestamp(EPOCH, timezone.utc)
    fig.savefig(HERE / (name + ".pdf"), metadata={"CreationDate": date, "ModDate": date})


def cylinder():
    fig, ax = plt.subplots(figsize=(6.25, 2.20), layout="constrained")
    ax.set(xlim=(-0.38, 6.28), ylim=(-0.6, 2.89))
    ax.set_axis_off()
    for x in range(4):
        ax.plot([x, x], [0, 1.7], color="#A2A9B0", linewidth=1.1)
    for y in (0, 0.85, 1.7):
        ax.plot([0, 3], [y, y], color=BLUE, linewidth=1.4)
        ax.plot(range(4), [y] * 4, "o", color=INK, markersize=4.5)
    ax.scatter([1.5], [0.85], marker="D", s=37, facecolors="white", edgecolors=ORANGE,
               linewidths=1.4, zorder=3)
    ax.add_patch(FancyArrowPatch((3, 1.88), (0, 1.88), connectionstyle="arc3,rad=0.24",
                                 arrowstyle="-|>", mutation_scale=10, color=BLUE,
                                 linestyle="--", linewidth=1.2))
    ax.text(1.5, 2.72, "Axial wrap (all rows)", ha="center", color=BLUE)
    ax.annotate("Axial direction", xy=(2.68, -0.36), xytext=(0.32, -0.36), va="center",
                arrowprops={"arrowstyle": "->", "color": BLUE}, color=BLUE)
    ax.text(3.57, 1.88, "Bond SSH", weight="bold", color=ORANGE)
    ax.text(3.57, 1.43, "Oscillator changes a hop.")
    ax.text(3.57, 0.72, "Holstein", weight="bold")
    ax.text(3.57, 0.27, "Oscillator couples to site density.")
    save_pdf(fig, "cylinder-schematic")
    plt.close(fig)


def helicity():
    fig, ax = plt.subplots(figsize=(6.25, 2.58), layout="constrained")
    # main.tex, eq:helicity-envelope, with t = U = tau and any integer W >= 1.
    # Then a = 1/(24 W) in SSH and 1/(8 W) in Holstein.
    for model, decay, color, style, marker in (
        ("Bond SSH", 48, BLUE, "-", "o"),
        ("Holstein", 16, ORANGE, "--", "s"),
    ):
        start = decay * math.log(9)
        ratios = [start + (260 - start) * i / 600 for i in range(601)]
        bounds = []
        for ratio in ratios:
            delta = math.exp(-ratio / decay)
            bounds.append(ratio * delta * (1 + delta) / (1 - delta) ** 3)
        ax.plot(ratios, bounds, label=model, color=color, linestyle=style, linewidth=2)
        ax.plot(ratios[0], bounds[0], marker=marker, color=color, markersize=4)
    ax.set(xlim=(30, 260), ylim=(1e-5, 40), yscale="log",
           xlabel=r"Cylinder aspect ratio $L/W$",
           ylabel=r"Upper bound on $|\rho_x|/\tau$")
    ax.spines[["right", "top"]].set_visible(False)
    ax.grid(axis="y", which="major", color="#DCE1E6", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, loc="lower left")
    save_pdf(fig, "helicity-envelope")
    fig.savefig(HERE / "helicity-envelope.png", dpi=192)
    plt.close(fig)


if __name__ == "__main__":
    os.environ["SOURCE_DATE_EPOCH"] = str(EPOCH)
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": INK,
                         "xtick.color": INK, "ytick.color": INK, "pdf.fonttype": 42})
    cylinder()
    helicity()
