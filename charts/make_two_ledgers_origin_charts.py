"""Charts for "Where the Two Ledgers Come From" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/where-the-two-ledgers-come-from
Two first pictures of price and two textbook causal chains.
"""
import os as _os, sys as _sys
_CHARTS_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_OUT_DIR = _os.path.join(_CHARTS_ROOT, 'out')
_os.makedirs(_OUT_DIR, exist_ok=True)
if _CHARTS_ROOT not in _sys.path:
    _sys.path.insert(0, _CHARTS_ROOT)

import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fpm_style
from fpm_style import BLUE, ORANGE, INK, INK2, MUTED, SURFACE
fpm_style.apply()
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = _OUT_DIR

# ① 两张「价格」的第一张图 -------------------------------------------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 4.6), dpi=200)
t = np.linspace(0, 4 * np.pi, 400)
a1.plot(t, 0.6 * np.sin(t), color=ORANGE, lw=2.4)
a1.axhline(0, color=INK, lw=1.8, ls="--")
a1.text(4 * np.pi + 0.2, 0, "value", va="center", fontsize=11, color=INK)
a1.text(1.1, 0.78, "price", fontsize=11, color=ORANGE)
a1.set_xlim(0, 4 * np.pi + 2.2); a1.set_ylim(-1.1, 1.2)
a1.set_xlabel("time", fontsize=10.5); a1.set_ylabel("price", fontsize=10.5)
a1.set_xticks([]); a1.set_yticks([]); fpm_style.strip(a1, keep=("bottom", "left"))
a1.set_title("China: price orbits value", loc="left", fontsize=12.5, color=ORANGE)
a1.text(0.0, -0.26, "Value = socially necessary labor time.\nPrice is how value shows up.", fontsize=9.3, color=INK2, transform=a1.transAxes, va="top")
q = np.linspace(0.5, 9.5, 50)
a2.plot(q, 10 - q, color=BLUE, lw=2.4); a2.plot(q, q, color=BLUE, lw=2.4)
a2.text(9.6, 0.4, "D", fontsize=12, color=BLUE); a2.text(9.6, 9.4, "S", fontsize=12, color=BLUE)
a2.plot([5], [5], "o", color=INK, ms=6)
a2.text(5.4, 4.6, "equilibrium", fontsize=10.5, color=INK)
a2.set_xlim(0, 11); a2.set_ylim(0, 11)
a2.set_xlabel("quantity", fontsize=10.5); a2.set_ylabel("price", fontsize=10.5)
a2.set_xticks([]); a2.set_yticks([]); fpm_style.strip(a2, keep=("bottom", "left"))
a2.set_title("US: price is the signal", loc="left", fontsize=12.5, color=BLUE)
a2.text(0.0, -0.26, "Price orbits nothing.\nIt carries the information itself.", fontsize=9.3, color=INK2, transform=a2.transAxes, va="top")
fig.suptitle("The first picture of \"price\" each classroom drew", x=0.02, ha="left", fontsize=14.5, y=1.02)
fig.text(0.02, -0.07, "Schematic, redrawn. Left: the value-law curve in Chinese high-school politics textbooks and study guides.\n"
         "Right: the supply-and-demand cross in US high-school economics textbooks.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-two-first-pictures-of-price.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ② 目录顺序 = 推导链 ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(9.6, 7.0), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 12.4); ax.axis("off")
def chain(x, items, color, title, sub):
    ax.text(x + 2.6, 11.65, title, fontsize=13, color=color, ha="center")
    ax.text(x + 2.6, 11.05, sub, fontsize=9.3, color=INK2, ha="center")
    ys = np.linspace(9.7, 1.6, len(items))
    for k, (txt, note) in enumerate(items):
        y = ys[k]
        ax.add_patch(FancyBboxPatch((x, y - 0.42), 5.2, 0.84, boxstyle="round,pad=0.04,rounding_size=0.12",
                                    fc=SURFACE, ec=color, lw=1.9))
        ax.text(x + 0.25, y + 0.08, txt, fontsize=10.6, color=INK, va="center")
        if note:
            ax.text(x + 0.25, y - 0.24, note, fontsize=8.2, color=INK2, va="center")
        if k < len(items) - 1:
            ax.annotate("", xy=(x + 2.6, ys[k + 1] + 0.46), xytext=(x + 2.6, y - 0.46),
                        arrowprops=dict(arrowstyle="->", color=color, lw=1.5))
chain(0.2, [("Lesson 1: the commodity", "use value + value"),
            ("Value = labor", "socially necessary labor time"),
            ("Price orbits value", "the law of value"),
            ("Ownership and distribution", "public ownership, to each by labor"),
            ("Lesson 2.2: the market", "arrives with three defects"),
            ("Macro control", "the state steps in, same lesson")],
      ORANGE, "China: Economic Common Sense", "required of every student, 3 years, 2 classes a week")
chain(6.6, [("Standard 1: scarcity", "opportunity cost"),
            ("Choice at the margin", "incentives, voluntary trade"),
            ("Markets and prices", "standard 7"),
            ("Price is the signal", "standard 8"),
            ("Market failure", "standard 16: government can help, sometimes"),
            ("Government failure", "standard 17, right after")],
      BLUE, "US: high-school economics", "about half of graduates, one semester")
ax.text(6.0, 0.55, "The table of contents is the derivation. The first lesson sets the direction of everything after it.",
        fontsize=10.2, color=INK, ha="center")
ax.set_title("Two textbooks, two orders of operations", loc="left", fontsize=15, pad=4)
fig.text(0.02, -0.01, "Schematic, no data. China: PEP Politics (Required) Grade 10, Vol. 1, c. 2000. US: NCEE Voluntary National Content Standards (1997) and Glencoe.",
         fontsize=7.3, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-two-textbook-chains.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)
print("ok")
