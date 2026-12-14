"""Charts for "Schneider's $22.6B Bet" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/schneiders-226b-bet-who-gets-to-be
Digital thread ownership map for Schneider Electric and PTC.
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
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = _OUT_DIR

fig, ax = plt.subplots(figsize=(8.6, 5.6), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 10); ax.axis("off")

def box(x, y, w, h, ec, lw=1.8, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.15",
                                fc=SURFACE, ec=ec, lw=lw, ls=ls))

# 上层:agent 层,还空着
box(0.3, 7.3, 11.4, 1.6, INK2, lw=1.6, ls="--")
ax.text(0.65, 8.38, "Agent layer:  who owns the brain?", fontsize=13, color=INK, va="center")
ax.text(0.65, 7.80, "Palantir, Databricks, Microsoft, hyperscalers, OEMs that build their own plants ...",
        fontsize=9.5, color=INK2, va="center")

# 中层:四段链条
stages = [
    ("Design", "Creo, Onshape", BLUE),
    ("Product record", "Windchill, Arena,\nCodebeamer", BLUE),
    ("Operations", "AVEVA", ORANGE),
    ("Field service", "ServiceMax", BLUE),
]
w, gap, x0, y = 2.55, 0.37, 0.3, 3.9
for i, (name, prods, c) in enumerate(stages):
    x = x0 + i * (w + gap)
    box(x, y, w, 2.2, c, lw=2.4)
    ax.text(x + 0.25, y + 1.62, name, fontsize=12.5, color=INK, va="center")
    ax.text(x + 0.25, y + 0.75, prods, fontsize=10, color=c, va="center")
    if i < 3:
        ax.annotate("", xy=(x + w + gap - 0.02, y + 1.1), xytext=(x + w + 0.07, y + 1.1),
                    arrowprops=dict(arrowstyle="->", color=INK2, lw=1.4))

# 底层:Cognite 数据层
box(0.3, 1.5, 11.4, 1.6, ORANGE, lw=2.4, ls="--")
ax.text(0.65, 2.55, "Cognite: one data model under all of it?", fontsize=12.5, color=INK, va="center")
ax.text(0.65, 1.95, "\\$3.1B, announced June 30, pending approval; to sit under AVEVA's CONNECT. Open to Windchill?",
        fontsize=9.5, color=ORANGE, va="center")

# 图例
ax.text(0.3, 0.75, "■", color=BLUE, fontsize=12, va="center")
ax.text(0.65, 0.75, "PTC: \\$205/share cash, \\$23.7B enterprise value (announced Oct 5)", fontsize=9.5, color=INK2, va="center")
ax.text(0.3, 0.25, "■", color=ORANGE, fontsize=12, va="center")
ax.text(0.65, 0.25, "Schneider already owns or is buying", fontsize=9.5, color=INK2, va="center")

ax.set_title("Schneider is assembling the digital thread.\nThe layer above it is still open.",
             loc="left", fontsize=15, pad=6)
fig.text(0.02, -0.01,
         "Sources: Schneider Electric and PTC announcements (Oct 5, 2026); Schneider Cognite announcement (June 30, 2026). "
         "Diagram, not data.",
         fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-11-schneider-digital-thread.png"), bbox_inches="tight", facecolor=SURFACE)
