"""Hand-drawn matplotlib theme for First Principles Manufacturing charts.

All values are computed deterministically in matplotlib; this module controls
only visual styling so data charts match the publication's whiteboard artwork.
"""
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager

BLUE, ORANGE = "#2a78d6", "#eb6834"
INK, INK2, MUTED = "#1a1a1a", "#52514e", "#a8a7a0"
SURFACE = "#fdfcf7"

FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FALLBACK_TTF = os.path.join(FONT_DIR, "Humor-Sans-1.0.ttf")


def _families():
    names = {f.name for f in font_manager.fontManager.ttflist}
    if "Chalkboard" in names:
        return ["Chalkboard", "DejaVu Sans"]
    fm = font_manager.fontManager
    if "Humor Sans" not in names and os.path.exists(FALLBACK_TTF):
        fm.addfont(FALLBACK_TTF)
    return ["Humor Sans", "DejaVu Sans"]


def apply():
    plt.xkcd(scale=0.6, length=80, randomness=1.2)
    mpl.rcParams.update({
        "font.family": _families(),
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "text.color": INK,
        "axes.edgecolor": INK2,
        "axes.labelcolor": INK2,
        "xtick.color": INK2,
        "ytick.color": INK2,
        "path.sketch": (0.6, 80, 1.2),
        "svg.fonttype": "none",
    })


def strip(ax, keep=("bottom",)):
    for name, sp in ax.spines.items():
        sp.set_visible(name in keep)
