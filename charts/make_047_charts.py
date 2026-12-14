"""Charts for "Factories Won't Buy the Next MES" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/factories-wont-buy-the-next-mes
One-order-one-harness architecture and how rework compounds into standing rules.
"""
import os as _os, sys as _sys
_CHARTS_ROOT = _os.path.dirname(_os.path.abspath(__file__))
_OUT_DIR = _os.path.join(_CHARTS_ROOT, 'out')
_os.makedirs(_OUT_DIR, exist_ok=True)
if _CHARTS_ROOT not in _sys.path:
    _sys.path.insert(0, _CHARTS_ROOT)

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import fpm_style
from fpm_style import BLUE, ORANGE, INK, INK2, MUTED, SURFACE

fpm_style.apply()
OUT = _OUT_DIR


def box(ax, x, y, w, h, title, note=None, color=INK2, fc=SURFACE, lw=1.8, fs=10.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12", fc=fc, ec=color, lw=lw))
    if note:
        ax.text(x + w / 2, y + h * 0.66, title, fontsize=fs, color=INK, ha="center", va="center")
        ax.text(x + w / 2, y + h * 0.28, note, fontsize=8.4, color=INK2, ha="center", va="center")
    else:
        ax.text(x + w / 2, y + h / 2, title, fontsize=fs, color=INK, ha="center", va="center")


def arrow(ax, a, b, color=INK2, lw=1.5, ls="-"):
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="->", color=color, lw=lw, linestyle=ls))


# 图 1:一张订单,按人分开的系统 vs 一套 harness
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 6.0), dpi=200)
for ax in (a1, a2):
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")

a1.text(5, 9.65, "Today: split by people", fontsize=13.5, color=ORANGE, ha="center")
box(a1, 3.2, 7.75, 3.6, 1.05, "One order", color=ORANGE, lw=2.2, fs=12)
rows = [("Sales", "CRM, email"), ("Planning", "ERP"), ("Shop floor", "MES"), ("Quality", "QMS, 8D"), ("Video", "an editor")]
xs = [0.05, 2.05, 4.05, 6.05, 8.05]
for x, (who, sysname) in zip(xs, rows):
    box(a1, x, 3.9, 1.85, 1.55, who, sysname, color=ORANGE, fs=9.8)
    arrow(a1, (5, 7.7), (x + 0.92, 5.52), color=ORANGE, ls="--")
for x in xs[:-1]:
    a1.annotate("", xy=(x + 2.0, 3.55), xytext=(x + 0.92, 3.55),
                arrowprops=dict(arrowstyle="<->", color=INK2, lw=1.2))
a1.text(5, 2.95, "pay again to connect them", fontsize=9.6, color=INK2, ha="center")
a1.text(5, 1.75, "In a small factory, the links are\nWeChat, Excel and a salesperson's head",
        fontsize=10.2, color=INK, ha="center", va="center")

a2.text(5, 9.65, "My bet: one harness, a set of skills", fontsize=13.5, color=BLUE, ha="center")
box(a2, 3.2, 7.75, 3.6, 1.05, "One order", color=BLUE, lw=2.2, fs=12)
arrow(a2, (5, 7.7), (5, 7.02), color=BLUE)
box(a2, 0.7, 5.75, 8.6, 1.2, "Harness", "context, permissions, records, checks", color=BLUE, lw=2.2, fs=12)
skills = ["Answer\ncustomer", "Issue work\norders", "Make\nvideo", "Rework"]
for k, s in enumerate(skills):
    x = 0.45 + k * 2.35
    box(a2, x, 3.55, 2.05, 1.35, s, color=BLUE, fs=9.8)
    arrow(a2, (x + 1.02, 5.68), (x + 1.02, 4.97), color=BLUE)
a2.text(5, 3.05, "skills: a few pages of plain language, a few small scripts", fontsize=9.3, color=INK2, ha="center")
box(a2, 0.7, 1.05, 4.05, 1.3, "A person signs off", "price, release, the fix", color=INK2, fs=10.2)
box(a2, 5.25, 1.05, 4.05, 1.3, "The old systems", "a ledger, rarely opened", color=MUTED, fs=10.2)

fig.text(0.02, 0.012, "Schematic, no data. Author's judgment.", fontsize=7.6, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-one-order-one-harness.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# 图 2:返工去了哪里
fig, ax = plt.subplots(figsize=(10.4, 5.2), dpi=200)
ax.set_xlim(0, 20); ax.set_ylim(0, 10); ax.axis("off")
W, H = 3.4, 1.45
xs = [0.1, 4.2, 8.3, 12.4, 16.5]


def row(y, items, color):
    for k, (x, (t, n)) in enumerate(zip(xs, items)):
        box(ax, x, y, W, H, t, n, color=color, fs=10)
        if k < len(items) - 1:
            arrow(ax, (x + W + 0.08, y + H / 2), (xs[k + 1] - 0.08, y + H / 2), color=color)


ax.text(0.1, 9.2, "A quality system keeps the record", fontsize=13, color=ORANGE)
row(6.85, [("Door hits exhaust", "rework"), ("8D report", "written up"), ("Filed", "nobody opens it"),
           ("Next side-door order", None), ("Door hits exhaust", "unless a veteran recalls")], ORANGE)
ax.text(0.1, 4.55, "A harness keeps the rule", fontsize=13, color=BLUE)
row(2.2, [("Door hits exhaust", "rework"), ("Rule drafted", "check exhaust first"), ("A person approves", "written into the skill"),
          ("Next side-door order", None), ("Agent stops it", "before the drawing")], BLUE)
ax.text(14.1, 1.55, "every later order reads the rule", fontsize=9.6, color=BLUE, ha="center")
ax.text(19.9, 9.2, "tuition paid again", fontsize=10.6, color=ORANGE, ha="right")
ax.text(19.9, 4.55, "tuition paid once", fontsize=10.6, color=BLUE, ha="right")
fig.text(0.02, 0.012, "Schematic, no data. The side-door case is hypothetical.", fontsize=7.6, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-rework-becomes-a-rule.png"), bbox_inches="tight", facecolor=SURFACE)
