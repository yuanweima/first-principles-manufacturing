"""Charts for "SaaS Is Dead. Free Killed It." (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/saas-is-dead-free-killed-it
Author benchmark (Oct 13, 2026) comparing NVIDIA SMLib (USD BRep) against OpenCascade.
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
fig = plt.figure(figsize=(9.2, 5.6), dpi=200)

# 左:速度(数据)
ax = fig.add_axes([0.07, 0.17, 0.42, 0.62])
rows = [("Is this point\ninside the shell?", 6.42, 0.014), ("Does this box\nfit inside?", 49.5, 7.7)]
for i, (lab, occt, sml) in enumerate(rows):
    y = 1 - i
    ax.barh(y + 0.17, occt, height=0.3, color=MUTED, ec=INK2)
    ax.barh(y - 0.17, sml, height=0.3, color=BLUE, ec=INK2)
    ax.text(occt * 1.25, y + 0.17, f"{occt:g} ms", va="center", fontsize=10, color=INK2)
    ax.text(sml * 1.25, y - 0.17, f"{sml:g} ms", va="center", fontsize=10, color=BLUE)
ax.set_xscale("log"); ax.set_xlim(0.005, 400)
ax.set_yticks([1, 0]); ax.set_yticklabels([r[0] for r in rows], fontsize=10.5)
ax.set_xticks([0.01, 0.1, 1, 10, 100]); ax.set_xticklabels(["0.01", "0.1", "1", "10", "100 ms"], fontsize=9)
fpm_style.strip(ax, keep=("bottom", "left"))
ax.text(0.005, 1.62, "Speed: free and fast", fontsize=12.5, color=INK)
ax.text(0.03, 0.55, "~450x faster", fontsize=11, color=BLUE)
ax.text(0.006, -0.62, "grey = OpenCascade   blue = SMLib", fontsize=9, color=INK2)

# 右:能不能托付(定性)
ax2 = fig.add_axes([0.53, 0.12, 0.45, 0.72]); ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis("off")
ax2.text(0.2, 9.35, "Trust: not yet", fontsize=12.5, color=INK)
items = [
    ("Read a 3.5 MB STEP", "1.5 s, 87 solids, volumes match", "only via a third-party wrapper", BLUE),
    ("Offset the shell 60 mm inward", "failed in every mode", "OpenCascade failed too", ORANGE),
    ("Boolean, called directly", "process crashed", "wrapper had patched 5 memory bugs", ORANGE),
]
for k, (t, res, note, c) in enumerate(items):
    y = 6.6 - k * 2.85
    ax2.add_patch(FancyBboxPatch((0.2, y), 9.5, 2.3, boxstyle="round,pad=0.05,rounding_size=0.15", fc=SURFACE, ec=c, lw=2.0))
    ax2.text(0.55, y + 1.65, t, fontsize=10.5, color=INK, va="center")
    ax2.text(0.55, y + 1.0, res, fontsize=10, color=c, va="center")
    ax2.text(0.55, y + 0.4, note, fontsize=9, color=INK2, va="center")

fig.suptitle("Five days after open-sourcing: NVIDIA's SMLib vs OpenCascade", x=0.07, ha="left", fontsize=14.5, y=0.97)
fig.text(0.07, 0.015, "Source: the author's one-day test, Oct 13, 2026 (SMLib 1.0.0 via USD BRep and smlibpy 0.2.3; OpenCascade via FreeCAD).\n"
         "Point test: 10,000 points, median time; box test: 200 equipment-sized boxes.", fontsize=7.5, color=INK2)
fig.savefig(os.path.join(OUT, "2026-10-20-smlib-vs-occt.png"), bbox_inches="tight", facecolor=SURFACE)
print("ok")
