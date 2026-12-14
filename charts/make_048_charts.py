"""Charts for "Two Agents Can Close a Deal in Thirty Seconds" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/two-agents-can-close-a-deal-in-thirty
2025 agent payment rails timeline, missing verification gap, photo vs. probe record, and locked vs. neutral trust.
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

fig, ax = plt.subplots(figsize=(10.4, 3.6), dpi=200)
ax.set_xlim(0, 21); ax.set_ylim(1.0, 7.2); ax.axis("off")
steps = [("Request", "buyer's agent", BLUE, "-"), ("Quotes", "hundreds of\nseller agents", BLUE, "-"),
         ("Negotiate", "two rounds each", BLUE, "-"), ("Pay", "Agent Pay, Visa,\nAP2, ACP", BLUE, "-"),
         ("Ship", "four weeks\nat sea", INK2, "-"), ("Verify", "no protocol", ORANGE, "--")]
W, H, gap = 2.95, 2.6, 0.5
for k, (t, n, c, ls) in enumerate(steps):
    x = 0.15 + k * (W + gap)
    ax.add_patch(FancyBboxPatch((x, 4.0), W, H, boxstyle="round,pad=0.04,rounding_size=0.15",
                                fc=SURFACE, ec=c, lw=2.4 if c != INK2 else 1.8, linestyle=ls))
    ax.text(x + W / 2, 4.0 + H * 0.68, t, fontsize=13, color=INK if c != ORANGE else ORANGE, ha="center", va="center")
    ax.text(x + W / 2, 4.0 + H * 0.3, n, fontsize=9, color=INK2, ha="center", va="center")
    if k < len(steps) - 1:
        ax.annotate("", xy=(x + W + gap - 0.05, 5.3), xytext=(x + W + 0.05, 5.3),
                    arrowprops=dict(arrowstyle="->", color=INK2, lw=1.4))
ax.annotate("", xy=(0.15 + 4 * (W + gap) - 0.1, 3.55), xytext=(0.15, 3.55),
            arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.6))
ax.text((0.15 + 4 * (W + gap)) / 2, 2.85, "built in 2025: agents can agree and pay in seconds", fontsize=10.5, color=BLUE, ha="center")
xv = 0.15 + 5 * (W + gap)
ax.text(xv + W / 2, 2.85, "the missing layer", fontsize=10.5, color=ORANGE, ha="center")
ax.text(xv + W / 2, 2.15, "weld, gas, wiring\nevidence a machine\ncan read", fontsize=8.6, color=INK2, ha="center", va="top")
ax.set_title("One agent-to-agent order for a custom food truck", loc="left", fontsize=14.5, pad=2)
fig.text(0.02, 0.015, "Schematic, no data. The order is hypothetical.", fontsize=7.6, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-agent-deal-missing-verify.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)


def box(ax, x, y, w, h, title, note=None, color=INK2, lw=1.9, fs=11, ls="-", tcolor=INK):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.15",
                                fc=SURFACE, ec=color, lw=lw, linestyle=ls))
    if note:
        ax.text(x + w / 2, y + h * 0.66, title, fontsize=fs, color=tcolor, ha="center", va="center")
        ax.text(x + w / 2, y + h * 0.3, note, fontsize=8.6, color=INK2, ha="center", va="center")
    else:
        ax.text(x + w / 2, y + h / 2, title, fontsize=fs, color=tcolor, ha="center", va="center")


# 图 0:2025 年四个 agent 支付协议(日期为数据,来自各家原发布)
import datetime as dt
fig, ax = plt.subplots(figsize=(10.4, 3.4), dpi=200)
ev = [(dt.date(2025, 4, 29), "Mastercard\nAgent Pay", 1), (dt.date(2025, 4, 30), "Visa\nIntelligent Commerce", -1),
      (dt.date(2025, 9, 16), "Google AP2\n60+ partners", 1), (dt.date(2025, 9, 29), "OpenAI + Stripe\nAgentic Commerce Protocol", -1)]
x0 = dt.date(2025, 1, 1)
xs = [(d - x0).days for d, _, _ in ev]
ax.set_xlim(0, 365); ax.set_ylim(-2.4, 2.4); ax.axis("off")
ax.plot([0, 365], [0, 0], color=INK2, lw=1.6)
for m in range(1, 13):
    xm = (dt.date(2025, m, 1) - x0).days
    ax.plot([xm, xm], [-0.08, 0.08], color=INK2, lw=1)
    ax.text(xm + 15, -0.38, dt.date(2025, m, 1).strftime("%b"), fontsize=8.5, color=INK2, ha="center")
for (d, lab, side), x in zip(ev, xs):
    ax.plot([x, x], [0, 0.95 * side], color=BLUE, lw=1.5)
    ax.scatter([x], [0], s=40, color=BLUE, zorder=3)
    ax.text(x, 1.35 * side, lab, fontsize=9.6, color=INK, ha="center", va="center")
    ax.text(x, 0.6 * side + (0.18 if side > 0 else -0.18), d.strftime("%b %-d"), fontsize=8, color=BLUE,
            ha="left" if side > 0 else "right", va="center")
ax.set_title("2025: rails for AI agents to pay", loc="left", fontsize=14, pad=2)
fig.text(0.02, 0.01, "Dates from each company's announcement. None covers whether the goods are right.", fontsize=7.6, color=INK2)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-agent-payment-rails-2025.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# 图 2:照片 vs 探头记录
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 4.6), dpi=200)
for a in (a1, a2):
    a.set_xlim(0, 10); a.set_ylim(0, 10); a.axis("off")
a1.text(5, 9.4, "A photo of the weld", fontsize=13.5, color=ORANGE, ha="center")
box(a1, 1.6, 4.4, 6.8, 3.8, "", color=ORANGE, lw=2.2)
a1.text(5, 6.3, "looks fine", fontsize=12, color=INK2, ha="center", va="center")
for k, t in enumerate(["can be chosen", "can be retouched", "can be taken of another truck"]):
    a1.text(5, 3.3 - k * 0.85, t, fontsize=10.3, color=INK, ha="center")
a2.text(5, 9.4, "A record from the probe", fontsize=13.5, color=BLUE, ha="center")
box(a2, 1.6, 4.4, 6.8, 3.8, "", color=BLUE, lw=2.2)
for k, t in enumerate(["order 0417, weld W-12", "probe UT-3, serial 2291", "2026-11-03 14:22:07", "result: full penetration"]):
    a2.text(2.1, 7.45 - k * 0.78, t, fontsize=9.6, color=INK, ha="left", va="center", family="DejaVu Sans Mono")
for k, t in enumerate(["written by the instrument", "tied to one order", "a buyer's agent can check it"]):
    a2.text(5, 3.3 - k * 0.85, t, fontsize=10.3, color=INK, ha="center")
fig.text(0.5, 0.06, "To a person they look about the same. To a machine they are different things.", fontsize=10.8, color=INK, ha="center")
fig.text(0.02, 0.005, "Schematic. The record fields are illustrative, not from a real order.", fontsize=7.6, color=INK2)
fig.tight_layout(rect=(0, 0.1, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-photo-vs-probe-record.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# 图 4:信任锁在平台里 vs 中立的验证层
fig, (a1, a2) = plt.subplots(1, 2, figsize=(10.4, 5.0), dpi=200)
for a in (a1, a2):
    a.set_xlim(0, 10); a.set_ylim(0, 10); a.axis("off")
a1.text(5, 9.5, "Trust locked inside a platform", fontsize=13, color=ORANGE, ha="center")
box(a1, 3.4, 7.2, 3.2, 1.2, "Buyer", color=INK2)
a1.add_patch(FancyBboxPatch((0.5, 1.3), 9.0, 5.0, boxstyle="round,pad=0.04,rounding_size=0.2", fc=SURFACE, ec=ORANGE, lw=2.2))
a1.text(5, 5.8, "Platform", fontsize=12, color=ORANGE, ha="center")
a1.text(5, 5.15, "warrants the parts, is the counterparty", fontsize=8.8, color=INK2, ha="center")
for k in range(3):
    box(a1, 1.0 + k * 2.9, 2.0, 2.4, 1.4, f"Shop {chr(65 + k)}", color=INK2, fs=10)
a1.annotate("", xy=(5, 6.38), xytext=(5, 7.15), arrowprops=dict(arrowstyle="<->", color=ORANGE, lw=1.6))
a1.text(5, 0.6, "the shops' track record stays with the platform", fontsize=9.4, color=INK, ha="center")
a2.text(5, 9.5, "A neutral verification layer", fontsize=13, color=BLUE, ha="center")
box(a2, 0.6, 7.2, 3.2, 1.2, "Buyer's agent", color=INK2, fs=10)
box(a2, 6.2, 7.2, 3.2, 1.2, "Seller's agent", color=INK2, fs=10)
box(a2, 1.2, 3.6, 7.6, 2.0, "Evidence travels with the order", "test records, certs, checked before it ships", color=BLUE, lw=2.2, fs=11.5)
a2.annotate("", xy=(3.0, 5.65), xytext=(2.2, 7.15), arrowprops=dict(arrowstyle="<-", color=BLUE, lw=1.5))
a2.annotate("", xy=(7.0, 5.65), xytext=(7.8, 7.15), arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.5))
a2.text(5, 2.5, "any buyer, any seller, any platform", fontsize=9.6, color=INK2, ha="center")
a2.text(5, 0.6, "the seller's track record travels with the seller", fontsize=9.4, color=INK, ha="center")
fig.text(0.02, 0.01, "Schematic, no data. Author's judgment.", fontsize=7.6, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(os.path.join(OUT, "2026-11-trust-locked-vs-neutral.png"), bbox_inches="tight", facecolor=SURFACE)
