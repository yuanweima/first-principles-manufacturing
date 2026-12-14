"""Charts for "The Brain Has Arrived" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/the-brain-has-arrived
Humanoid shipments, OSWorld partial vs. strict scores, and brain-spine-wiring stack.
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

# ① 出货 ---------------------------------------------------------------------
h1_2026, growth, china = 25_000, 4.321, 19_000
h1_2025 = h1_2026 / (1 + growth)
fig, ax = plt.subplots(figsize=(8.6, 4.8), dpi=200)
ax.bar([0], [h1_2025], width=0.55, color=MUTED, ec=INK2)
ax.bar([1], [china], width=0.55, color=ORANGE, ec=INK2)
ax.bar([1], [h1_2026 - china], bottom=[china], width=0.55, color=BLUE, ec=INK2)
ax.text(0, h1_2025 + 700, f"~{h1_2025/1000:.1f}k", ha="center", fontsize=12, color=INK2)
ax.text(1, h1_2026 + 700, "~25k", ha="center", fontsize=13, color=INK)
ax.text(1.33, china / 2, "China ~19k\n(77.9%)", va="center", fontsize=10.5, color=ORANGE)
ax.text(1.33, china + (h1_2026 - china) / 2, "Rest of world", va="center", fontsize=10.5, color=BLUE)
ax.annotate("", xy=(0.78, h1_2026 * 0.82), xytext=(0.22, h1_2025 + 2600),
            arrowprops=dict(arrowstyle="->", color=INK, lw=1.8, connectionstyle="arc3,rad=-0.25"))
ax.text(0.28, h1_2026 * 0.62, "+432%\n= 5.3x", fontsize=14, color=INK)
ax.set_xticks([0, 1]); ax.set_xticklabels(["H1 2025", "H1 2026"], fontsize=12)
ax.set_xlim(-0.6, 2.0); ax.set_ylim(0, 29_000); ax.set_yticks([])
fpm_style.strip(ax)
ax.set_title("The bodies are shipping: humanoid robots, global shipments", loc="left", fontsize=14.5, pad=8)
fig.text(0.02, -0.03, "Source: IDC, Sept 29, 2026 (H1 2026: nearly 25,000 units, +432.1% YoY; China over 19,000).\n"
         "H1 2025 is back-calculated from IDC's growth rate.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-14-humanoid-shipments.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ② 大脑 / 神经 / 脊髓 ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(8.6, 6.2), dpi=200)
ax.set_xlim(0, 12); ax.set_ylim(0, 11.2); ax.axis("off")
box(ax, 0.3, 8.0, 7.2, 1.9, BLUE, lw=2.4)
ax.text(0.65, 9.3, "Brain: the LLM agent", fontsize=13, color=INK, va="center")
ax.text(0.65, 8.6, "understands, analyzes, decides", fontsize=10.5, color=BLUE, va="center")
box(ax, 0.3, 5.6, 7.2, 1.2, INK2, lw=1.8, ls="--")
ax.text(0.65, 6.2, "Nerves: MCP, the wiring", fontsize=12, color=INK2, va="center")
box(ax, 0.3, 2.0, 7.2, 2.4, ORANGE, lw=2.4)
ax.text(0.65, 3.75, "Spine: the classic stack", fontsize=13, color=INK, va="center")
ax.text(0.65, 3.05, "control, motion planning, hand-eye calibration,", fontsize=10.5, color=ORANGE, va="center")
ax.text(0.65, 2.5, "simulation: deterministic, no favors", fontsize=10.5, color=ORANGE, va="center")
for y0, y1 in [(8.0, 6.85), (5.6, 4.45)]:
    ax.annotate("", xy=(2.6, y1), xytext=(2.6, y0 - 0.02), arrowprops=dict(arrowstyle="->", color=INK2, lw=1.5))
ax.text(2.8, 7.42, "intent, tool calls", fontsize=9.5, color=INK2, va="center")
ax.text(2.8, 5.02, "commands", fontsize=9.5, color=INK2, va="center")
ax.annotate("", xy=(7.65, 9.1), xytext=(7.65, 3.2),
            arrowprops=dict(arrowstyle="->", color=ORANGE, lw=2.6, connectionstyle="arc3,rad=0.5"))
ax.text(10.0, 6.75, "checks", fontsize=11.5, color=ORANGE, ha="center")
ax.text(10.0, 6.15, "pass or refuse", fontsize=11.5, color=ORANGE, ha="center")
ax.text(0.3, 1.2, "The planner won't drive through a fixture because the agent said it was fine.", fontsize=9.5, color=INK2)
ax.text(0.3, 0.6, "VLA where it fits. No bet on pure end-to-end.", fontsize=9.5, color=INK2)
ax.set_title("Wire the brain in. Don't rewrite the robot.", loc="left", fontsize=15, pad=6)
fig.text(0.02, -0.01, "Diagram, not data.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-14-brain-spine-wiring.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)

# ③ OSWorld 2.0 ---------------------------------------------------------------
partial, strict = 77.9, 41.7
fig, ax = plt.subplots(figsize=(8.6, 3.6), dpi=200)
ax.barh([1], [partial], height=0.5, color=BLUE, ec=INK2)
ax.barh([0], [strict], height=0.5, color=ORANGE, ec=INK2)
ax.text(partial + 1.2, 1, f"{partial}%", va="center", fontsize=13, color=INK)
ax.text(strict + 1.2, 0, f"{strict}%", va="center", fontsize=13, color=INK)
ax.set_yticks([0, 1]); ax.set_yticklabels(["Strict: every check passed", "Partial: average score"], fontsize=11)
ax.set_xlim(0, 100); ax.set_xticks([0, 25, 50, 75, 100]); ax.set_xticklabels(["0", "25", "50", "75", "100%"], fontsize=10)
fpm_style.strip(ax, keep=("bottom", "left"))
ax.text(strict + 9, 0.5, "the gap = \"almost closes the loop\"", fontsize=10.5, color=INK2, va="center")
ax.set_title("Claude Fable 5.1 on OSWorld 2.0: 108 long computer-use tasks", loc="left", fontsize=13.5, pad=8)
fig.text(0.02, -0.06, "Source: Anthropic, Claude Fable 5.1 & Mythos 5.1 System Card, sec. 8.14.3. Pass@1, mean of 5 runs;\n"
         "tasks where production safeguards intervened scored zero.", fontsize=7.5, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-14-osworld-partial-strict.png"), bbox_inches="tight", facecolor=SURFACE)
plt.close(fig)
print("ok")
