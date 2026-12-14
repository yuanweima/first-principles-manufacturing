"""Charts for "Where the Two Ledgers Come From" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/where-the-two-ledgers-come-from
US states requiring an economics course for high-school graduation (CEE historical survey).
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
OUT = _OUT_DIR
yrs = [1998, 2000, 2002, 2004, 2007, 2009, 2011]; n = [13, 13, 14, 14, 17, 21, 22]
fig, ax = plt.subplots(figsize=(8.8, 5.0), dpi=200)
ax.axhline(100, color=ORANGE, lw=2.6)
ax.text(1998, 102.5, "China: every high-school student, required, 2 periods a week for 3 years", fontsize=10.3, color=ORANGE)
pct = [round(v / 50 * 100) for v in n]
ax.plot(yrs, pct, color=BLUE, lw=2.6, marker="o", ms=5)
for x, v, k in zip(yrs, pct, n):
    ax.text(x, v - 6.5, f"{k} states", ha="center", fontsize=8.6, color=BLUE)
ax.text(2004.6, 8, "US states requiring an economics\ncourse to graduate (% of 50)", fontsize=10, color=BLUE)
ax.plot([1998, 2005], [45, 45], color=INK2, lw=2.0, ls="--")
ax.plot([2009], [58], "s", color=INK2, ms=6)
ax.text(1998, 47.5, "US graduates who took an economics course: about 45%", fontsize=9.6, color=INK2)
ax.text(2009.25, 59, "58%", fontsize=9.6, color=INK2)
ax.set_xlim(1997, 2012); ax.set_ylim(0, 112)
ax.set_xticks(yrs); ax.set_xticklabels([str(y) for y in yrs], fontsize=10)
ax.set_yticks([0, 25, 50, 75, 100]); ax.set_yticklabels(["0", "25", "50", "75", "100%"], fontsize=9.5)
fpm_style.strip(ax, keep=("bottom", "left"))
ax.set_title("Who had to learn it", loc="left", fontsize=14.5, pad=8)
fig.text(0.02, -0.06, "Sources: Council for Economic Education, Survey of the States 2011 (historical table); Walstad & Rebeck 2012\n"
         "(about 45% of graduates 1990-2005; 58% in 2009, incl. college-level courses); China: national high-school curriculum plan.",
         fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-who-had-to-learn-it.png"), bbox_inches="tight", facecolor=SURFACE)
print("ok")
