"""Charts for "Schneider's $22.6B Bet" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/schneiders-226b-bet-who-gets-to-be
Industrial software M&A deal sizes, read-vs-write path split, and verification loop.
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

def box(ax, x, y, w, h, ec, lw=1.8, ls="-"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.15",
                                fc=SURFACE, ec=ec, lw=lw, ls=ls))

# ① 交易体量 ---------------------------------------------------------------
deals = [  # (label, US$B, owner)
    ("Schneider → PTC (2026, EV)", 23.7, "schneider"),
    ("Siemens → Altair (2025, EV)", 10.0, "siemens"),
    ("Siemens → Mentor (2017)", 4.5, "siemens"),
    ("Siemens → UGS (2007)", 3.5, "siemens"),
    ("Schneider → Cognite (2026, pending)", 3.1, "schneider"),
    ("Rockwell → 8.4% of PTC (2018)", 1.0, "rockwell"),
    ("Siemens → Mendix (2018, €0.6B)", 0.7, "siemens"),
]
color = {"schneider": ORANGE, "siemens": BLUE, "rockwell": MUTED}
fig, ax = plt.subplots(figsize=(8.6, 5.0), dpi=200)
ys = list(range(len(deals)))[::-1]
for y, (lab, v, who) in zip(ys, deals):
    ax.barh(y, v, color=color[who], height=0.62)
    ax.text(v + 0.3, y, f"${v:g}B", va="center", fontsize=10.5, color=INK)
ax.set_xlim(0, 27); ax.set_xticks([])
fpm_style.strip(ax, keep=("left",))
sie = sum(v for _, v, w in deals if w == "siemens")
# 对照条:西门子文中四笔叠加
yc = -1.3
left = 0
for lab, v, who in deals:
    if who == "siemens":
        ax.barh(yc, v, left=left, color=BLUE, height=0.62, edgecolor=SURFACE, lw=1.5)
        left += v
ax.text(sie + 0.3, yc, f"~${sie:.1f}B", va="center", fontsize=10.5, color=BLUE)
ax.set_yticks(ys + [yc]); ax.set_yticklabels([d[0] for d in deals] + ["Siemens' four, combined (2007–2025)"], fontsize=10.5)
ax.get_yticklabels()[-1].set_color(BLUE)
ax.set_ylim(-2.0, len(deals) - 0.4)
ax.set_title("One check from Schneider is bigger than\nthe four Siemens deals in this story combined.",
             loc="left", fontsize=14.5, pad=8)
fig.text(0.02, -0.02,
         "US$ billions; deal or enterprise value as announced. Only the deals this piece names are shown;\n"
         "Siemens made other software acquisitions in between. Sources: Schneider, Siemens, PTC releases and SEC filings.",
         fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-11-deal-sizes.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ② 读路径 / 写路径 ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.6, 4.6), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 8.3); ax.axis("off")
box(ax, 0.3, 1.2, 5.4, 6.6, MUTED, lw=2.0, ls="--")
box(ax, 6.3, 1.2, 5.4, 6.6, ORANGE, lw=2.6)
ax.text(0.7, 7.05, "Read path", fontsize=14, color=INK)
ax.text(0.7, 6.35, "models will dissolve it", fontsize=10.5, color=INK2)
for i, t in enumerate(["search across systems", "understand a drawing", "align Windchill, SAP, PDFs"]):
    ax.text(0.9, 5.2 - i * 1.25, "·  " + t, fontsize=11, color=INK2, va="top")
ax.text(6.7, 7.05, "Write path", fontsize=14, color=INK)
ax.text(6.7, 6.35, "stays, and matters more with more agents", fontsize=10.5, color=ORANGE)
for i, t in enumerate(["which revision is released", "who approved this change", "what you hand the auditor"]):
    ax.text(6.9, 5.2 - i * 1.25, "·  " + t, fontsize=11, color=INK, va="top")
ax.text(0.3, 0.45, "An agent can read through the tangle. It can't declare by reasoning which BOM is the released one.",
        fontsize=10, color=INK2)
ax.set_title("PLM sells two things. AI only eats one of them.", loc="left", fontsize=15, pad=6)
fig.text(0.02, -0.01, "Diagram, not data.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-11-read-write-path.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ③ 大脑-脊髓-地板 + 验证闭环 --------------------------------------------------
fig, ax = plt.subplots(figsize=(8.6, 6.0), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 11); ax.axis("off")
rows = [
    (8.1, "Brain: AI orchestration + digital twin", "what should be", BLUE, "-"),
    (5.1, "Spinal cord: PLCs, safety controllers", "deterministic, sub-millisecond", INK2, "-"),
    (2.1, "Floor: the robot and the part", "what is", ORANGE, "-"),
]
for y, t, sub, c, ls in rows:
    box(ax, 0.3, y, 7.0, 1.7, c, lw=2.4, ls=ls)
    ax.text(0.65, y + 1.12, t, fontsize=12.5, color=INK, va="center")
    ax.text(0.65, y + 0.5, sub, fontsize=10, color=c, va="center")
for y0, y1 in [(8.1, 6.8), (5.1, 3.8)]:
    ax.annotate("", xy=(3.8, y1 + 0.02), xytext=(3.8, y0 - 0.02),
                arrowprops=dict(arrowstyle="->", color=INK2, lw=1.5))
ax.text(4.0, 7.45, "command", fontsize=9.5, color=INK2, va="center")
ax.text(4.0, 4.45, "execute", fontsize=9.5, color=INK2, va="center")
# 验证闭环:地板 → 测量 → 比对 → 纠偏 → 大脑
ax.annotate("", xy=(7.45, 8.95), xytext=(7.45, 2.95),
            arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2.6,
                            connectionstyle="arc3,rad=0.55"))
ax.text(9.75, 6.55, "measure", fontsize=11.5, color=ORANGE, ha="center")
ax.text(9.75, 5.95, "compare", fontsize=11.5, color=ORANGE, ha="center")
ax.text(9.75, 5.35, "correct", fontsize=11.5, color=ORANGE, ha="center")
ax.text(0.3, 1.25, "Between twin and part: hand-eye and TCP calibration, casting variation, tool wear, fixture repeatability.",
        fontsize=9.3, color=INK2)
ax.text(0.3, 0.6, "The CAD edge and the real edge are often a few tenths of a millimeter apart.",
        fontsize=9.3, color=INK2)
ax.set_title("Whoever owns the loop that checks the floor\nowns the brain.", loc="left", fontsize=15, pad=6)
fig.text(0.02, -0.01, "Diagram, not data.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-11-verification-loop.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)
