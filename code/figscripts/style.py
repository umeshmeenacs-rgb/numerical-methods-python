"""Shared look for all book figures."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIG = Path(__file__).resolve().parent.parent.parent / "figures"
FIG.mkdir(exist_ok=True)

BLUE = "#1F4E79"
ORANGE = "#E65100"
GREEN = "#2E7D32"
RED = "#B71C1C"
PURPLE = "#5E35B1"
GRAY = "#757575"
COLORS = [BLUE, ORANGE, GREEN, PURPLE, RED, GRAY]

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.titlesize": 10.5,
    "axes.labelsize": 10,
    "legend.fontsize": 9,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "lines.linewidth": 1.6,
    "axes.prop_cycle": matplotlib.cycler(color=COLORS),
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.04,
})


def fig(w=5.6, h=3.2, **kw):
    return plt.subplots(figsize=(w, h), **kw)


def save(f, name):
    f.savefig(FIG / f"{name}.pdf")
    plt.close(f)
