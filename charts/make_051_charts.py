"""Charts for "The Water Level Didn't Rise. The Ground Got Flatter." (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/the-water-level-didnt-rise-the-ground
China AI short-drama supply flood and global trade/origin-rule walls timeline.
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

# ---------- 图 1:AI 短剧,供给爆发与命中率(DataEye 抖音 2026 H1 + DataEye 成本测算) ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.4), dpi=200, gridspec_kw={"width_ratios": [1.6, 1]})
labels = ["New AI dramas\non Douyin", "Passed 50M plays\n(break-even)", "Passed 100M\nplays"]
vals = [221_900, 2_886, 1_055]
bars = a1.barh(labels[::-1], vals[::-1], color=[BLUE, BLUE, MUTED][::-1], height=0.55)
a1.set_xscale("log"); a1.set_xlim(500, 1_000_000)
for b, v, t in zip(bars, vals[::-1], ["0.48%", "1.3%", "100%"]):
    a1.text(v * 1.25, b.get_y() + b.get_height() / 2, f"{v:,}  ({t})", va="center", fontsize=10, color=INK)
a1.set_title("Supply exploded, hits did not", loc="left", fontsize=13)
a1.set_xlabel("titles, H1 2026 (log scale)", fontsize=9)
a1.spines[["top", "right"]].set_visible(False)

cost = [1_500_000, 200_000]
b2 = a2.bar(["Live-action\npremium drama", "AI\nrealistic drama"], cost, color=[MUTED, ORANGE], width=0.55)
a2.text(0, cost[0] * 1.03, "~¥1.5M", ha="center", fontsize=10.5)
a2.text(1, cost[1] * 1.15, "under ¥200k", ha="center", fontsize=10.5, color=ORANGE)
a2.set_ylim(0, 1_800_000); a2.set_yticks([])
a2.spines[["top", "right", "left"]].set_visible(False)
a2.set_title("Cost per drama", loc="left", fontsize=13)
fig.text(0.02, 0.01, "Sources: DataEye, H1 2026 AI drama report (Douyin only); DataEye cost estimate via TMTPost, Jul 2026. "
         "50M plays is DataEye's break-even line.", fontsize=7.4, color=INK2)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-ai-drama-flood.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ---------- 图 2:墙的时间线,从查货到查零件和所有权 ----------
ev = [  # (x 位置, 日期, 事件, 查什么: 'goods' | 'parts')
    (0.0, "Oct 2024", "EU duties on\nChinese BEVs", "goods"),
    (1.0, "2025", "China's car exports\nto EU up ~30%, mostly\nhybrids and gas cars", "result"),
    (2.0, "Dec 2025", "USTR's USMCA agenda:\nthird-country content,\ninvestment screening", "parts"),
    (3.0, "Jan 2026", "Mexico: up to 50%\non cars from\nnon-FTA countries", "goods"),
    (4.0, "Mar 2026", "EU Industrial\nAccelerator Act (draft):\nMade in EU, FDI terms", "parts"),
    (5.0, "Jul 2026", "US declines to renew\nUSMCA as is;\nannual reviews", "parts"),
    (6.0, "Oct 2026", "EU quota: 350,000\nhybrids a year\nfrom Dec 1", "goods"),
]
col = {"goods": BLUE, "parts": ORANGE, "result": INK2}
fig, ax = plt.subplots(figsize=(10.4, 4.2), dpi=200)
ax.set_xlim(-0.6, 6.6); ax.set_ylim(-2.2, 2.4); ax.axis("off")
ax.plot([-0.4, 6.4], [0, 0], color=INK2, lw=1.4)
for i, (x, d, t, k) in enumerate(ev):
    up = i % 2 == 0
    y = 0.55 if up else -0.55
    ax.plot([x, x], [0, y * 0.75], color=col[k], lw=1.4)
    ax.scatter([x], [0], s=60, color=col[k], zorder=3, linestyle="--" if k == "result" else "-")
    ax.text(x, y, d, ha="center", va="bottom" if up else "top", fontsize=10, color=col[k])
    ax.text(x, y + (0.32 if up else -0.32), t, ha="center", va="bottom" if up else "top", fontsize=8.4, color=INK)
ax.text(-0.5, 2.25, "Tariffs check where the goods come from. The new rules check the parts and the owner.",
        fontsize=12.5, color=INK, ha="left")
ax.scatter([4.35], [-2.0], s=40, color=BLUE); ax.text(4.45, -2.0, "checks the goods", va="center", fontsize=8.6, color=BLUE)
ax.scatter([5.5], [-2.0], s=40, color=ORANGE); ax.text(5.6, -2.0, "checks parts / ownership", va="center", fontsize=8.6, color=ORANGE)
fig.text(0.02, 0.01, "Sources: European Commission; ACEA; USTR (Dec 2025 report, Jul 1 2026 statement); "
         "Mexico News Daily; Borderlex. EU act is a proposal.", fontsize=7.4, color=INK2)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-walls-timeline.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)
print("ok")
