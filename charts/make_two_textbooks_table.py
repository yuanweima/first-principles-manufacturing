"""Charts for "Where the Two Ledgers Come From" (First Principles Manufacturing).
Essay: https://www.firstprinciplesmfg.com/p/where-the-two-ledgers-come-from
Side-by-side comparison table of identical economic terms across two textbook traditions.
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
rows = [
    ("Lesson one", "The commodity: use value + value;\nvalue = human labor", "Scarcity: limited resources,\nunlimited wants; opportunity cost"),
    ("Price", "How value shows up;\n\"fluctuates around value\"", "A signal: \"sends signals and\nprovides incentives\""),
    ("The market", "Enters in lesson two with three\ndefects: spontaneity, blindness, lag", "Enters in chapters 4-6:\n\"neutral, flexible\""),
    ("Government", "Follows the defects: macro-control\nas socialism's advantage", "Market failure (std. 16), then\ngovernment failure (std. 17)"),
    ("Income", "To each according to labor,\nplus other forms", "\"The market value of the\nresources they sell\" (std. 13)"),
    ("Overproduction", "The root of crises", "Doesn't appear; trade deficits\n\"tend to self-correct\""),
    ("Who studies it", "Every student, 3 years,\n~100 points on the exam", "About half, one semester,\nmostly untested"),
    ("Outside class", "Almost nothing", "Junior Achievement, Stock Market\nGame, Free to Choose, Econ 101"),
]
fig, ax = plt.subplots(figsize=(9.4, 8.2), dpi=200)
ax.set_xlim(0, 10); ax.set_ylim(0, len(rows) + 1.3); ax.axis("off")
top = len(rows) + 0.55
ax.text(2.35, top, "China: Economic Common Sense\n(PEP, before 2004)", fontsize=11.5, color=ORANGE, va="center")
ax.text(6.25, top, "US: high-school economics\n(NCEE standards, Glencoe)", fontsize=11.5, color=BLUE, va="center")
for i, (k, cn, us) in enumerate(rows):
    y = len(rows) - i - 0.45
    ax.plot([0.1, 9.9], [y + 0.5, y + 0.5], color=MUTED, lw=0.8)
    ax.text(0.15, y, k, fontsize=11, color=INK, va="center")
    ax.text(2.35, y, cn, fontsize=9.6, color=INK2, va="center")
    ax.text(6.25, y, us, fontsize=9.6, color=INK2, va="center")
ax.set_title("Same word, two textbooks", loc="left", fontsize=15, pad=4)
fig.text(0.02, 0.0, "Sources: PEP Ideology and Politics (Required) Grade 10; NCEE Voluntary National Content Standards (1997, 2nd ed. 2010); Glencoe, Economics: Principles and Practices.",
         fontsize=7.2, color=INK2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "2026-10-two-textbooks-side-by-side.png"), bbox_inches="tight", facecolor=SURFACE)
print("ok")
