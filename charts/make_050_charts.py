"""Charts for "Meta's Muse Is Half a Personal Superagent" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/metas-muse-is-half-a-personal-super
AI glasses weight comparison, China retail volume, and ecosystem positioning.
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
import fpm_style
from fpm_style import BLUE, ORANGE, INK, INK2, MUTED, SURFACE
fpm_style.apply()
OUT = _OUT_DIR

# ---------- 图 1:谁在买,谁在造带屏款 ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.6), dpi=200, gridspec_kw={"width_ratios": [1.15, 1]})
reg = [("North America", 37), ("Western Europe", 30), ("China", 6), ("India", 2), ("Rest of world", 25)]
cols = [MUTED, MUTED, ORANGE, MUTED, "#d9d9d9"]
w, _ = a1.pie([v for _, v in reg], colors=cols, startangle=90, counterclock=False,
              wedgeprops=dict(width=0.38, edgecolor=SURFACE, linewidth=2))
for (lab, v), wedge in zip(reg, w):
    import math
    ang = math.radians((wedge.theta1 + wedge.theta2) / 2)
    x, y = 1.18 * math.cos(ang), 1.18 * math.sin(ang)
    a1.text(x, y, f"{lab}\n{v}%", ha="center", va="center", fontsize=9.5,
            color=ORANGE if lab == "China" else INK)
a1.set_title("Where smart glasses ship (H2 2025)\nMeta alone: 82% of global shipments", loc="left", fontsize=12.5)
bars = a2.bar(["All smart\nglasses", "With a display\n(AR/ER)"], [23.3, 87.4], color=[MUTED, ORANGE], width=0.55)
for b, v in zip(bars, [23.3, 87.4]):
    a2.text(b.get_x() + b.get_width() / 2, v + 2, f"{v}%", ha="center", fontsize=12, color=INK)
a2.set_ylim(0, 100); a2.set_yticks([])
a2.spines[["top", "right", "left"]].set_visible(False)
a2.set_title("Chinese brands' share of\nglobal shipments (2025)", loc="left", fontsize=12.5)
fig.text(0.02, 0.01, "Sources: Counterpoint, Global Smart Glasses Shipments H2 2025 (regions, Meta share); "
         "IDC China, Mar 2026 (brand shares). Different firms, different scopes: read each panel on its own.",
         fontsize=7.2, color=INK2)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-ai-glasses-who-wins.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ---------- 图 2:重量阶梯 ----------
items = [  # (label, low, high, kind)
    ("Ordinary glasses (frame + lenses)", 20, 40, "plain"),
    ("Huawei AI Glasses (frame, no display)", 35.5, 35.5, "nodisp"),
    ("Xiaomi AI Glasses (no display)", 40, 40, "nodisp"),
    ("Ray-Ban Meta Gen 2 (no display)", 48, 53, "nodisp"),
    ("Quark S1 (dual display)", 51, 52, "disp"),
    ("Meta Ray-Ban Display (one display)", 69, 70, "disp"),
]
col = {"plain": MUTED, "nodisp": BLUE, "disp": ORANGE}
fig, ax = plt.subplots(figsize=(10.4, 4.2), dpi=200)
ax.axvspan(35, 40, color=BLUE, alpha=0.10)
ax.text(37.5, len(items) - 0.35, "35-40 g\nXiaomi's target", ha="center", va="bottom", fontsize=9, color=BLUE)
for i, (lab, lo, hi, k) in enumerate(items[::-1]):
    if hi > lo:
        ax.plot([lo, hi], [i, i], color=col[k], lw=6, solid_capstyle="round")
    else:
        ax.scatter([lo], [i], s=70, color=col[k], zorder=3)
    ax.text(hi + 1.5, i, f"{lo:g} g" if hi == lo else f"{lo:g}-{hi:g} g", va="center", fontsize=9.5, color=INK)
ax.set_yticks(range(len(items))); ax.set_yticklabels([x[0] for x in items[::-1]], fontsize=9.5)
ax.set_xlim(15, 80); ax.set_ylim(-0.6, len(items) + 0.4); ax.set_xlabel("weight (g)")
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("The lightest AI glasses already weigh what glasses weigh. Displays still add 10-30 g.",
             loc="left", fontsize=11.5)
fig.text(0.02, 0.01, "Sources: retailer guides (ordinary glasses); Geekpark interview (Xiaomi target); Xinjingbao (Huawei, frame weight); Xiaomi launch coverage; "
         "Android Central, MobileSyrup (Ray-Ban Meta); IT Home (Quark S1); UploadVR, Tom's Guide (Meta Display).",
         fontsize=7.0, color=INK2)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-ai-glasses-weight.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ---------- 图 3:中国零售,量增额减 ----------
fig, ax = plt.subplots(figsize=(8.4, 4.0), dpi=200)
import numpy as np
x = np.arange(2); wdt = 0.34
vol = [85.5, 14.3]; val = [98.7, -4.3]
b1 = ax.bar(x - wdt / 2, vol, wdt, color=BLUE, label="units sold, YoY")
b2 = ax.bar(x + wdt / 2, val, wdt, color=ORANGE, label="retail revenue, YoY")
for bars, vs in ((b1, vol), (b2, val)):
    for b, v in zip(bars, vs):
        ax.text(b.get_x() + b.get_width() / 2, v + (3 if v >= 0 else -9), f"{v:+.1f}%", ha="center", fontsize=10.5, color=INK)
ax.axhline(0, color=INK2, lw=1)
ax.set_xticks(x); ax.set_xticklabels(["H1 2026", "Q3 2026"], fontsize=11)
ax.set_ylim(-20, 115); ax.set_yticks([])
ax.spines[["top", "right", "left"]].set_visible(False)
ax.legend(frameon=False, fontsize=9.5, loc="upper right")
ax.set_title("China's glasses market: more units, less money (avg price ¥1,542, -16.2%)", loc="left", fontsize=11.5)
fig.text(0.02, 0.01, "Source: RUNTO China all-channel retail, H1 2026 and Q3 2026 (via Sina Tech, CNMO).",
         fontsize=7.2, color=INK2)
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-ai-glasses-china-retail.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)
print("ok")
