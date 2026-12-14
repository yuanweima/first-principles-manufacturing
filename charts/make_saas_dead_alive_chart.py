"""Charts for "SaaS Is Dead. Free Killed It." (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/saas-is-dead-free-killed-it
Three things free code killed vs. three things that survive.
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
fig, ax = plt.subplots(figsize=(9.2, 5.8), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 10.2); ax.axis("off")

def card(x, y, w, h, ec, title, sub, ls="-", tc=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.15", fc=SURFACE, ec=ec, lw=2.1, ls=ls))
    ax.text(x + 0.3, y + h - 0.5, title, fontsize=12, color=tc, va="center")
    ax.text(x + 0.3, y + 0.5, sub, fontsize=9.3, color=INK2, va="center")

ax.text(0.3, 8.75, "What free killed", fontsize=13.5, color=MUTED)
dead = [("Code as the moat", "anyone with an AI can build X in a month"),
        ("The per-seat license", "the caller is an agent, not a person"),
        ("The feature checklist", "a look-alike repo in two days")]
for i, (t, s) in enumerate(dead):
    card(0.3, 6.25 - i * 2.35, 5.2, 1.85, MUTED, t, s, ls="--", tc=MUTED)

ax.text(6.5, 8.75, "What survives, cheapest to dearest", fontsize=13.5, color=INK)
live = [("Workflow", "who sits closest to the user: muscle memory", BLUE),
        ("Data", "who owns the flywheel: real usage", BLUE),
        ("Trust", "who goes to jail when the drawing is wrong", ORANGE)]
for i, (t, s, c) in enumerate(live):
    card(6.5, 6.25 - i * 2.35, 5.2, 1.85, c, t, s)
ax.annotate("", xy=(11.95, 1.75), xytext=(11.95, 8.0), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2.0))
ax.text(12.12, 4.9, "more\nexpensive", fontsize=8.5, color=ORANGE, ha="left", va="center")

ax.set_title("SaaS didn't die. Three things did.", loc="left", fontsize=15, pad=4)
fig.text(0.02, 0.0, "Diagram, not data.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-20-saas-dead-alive.png"), bbox_inches="tight", facecolor=SURFACE)
print("ok")
