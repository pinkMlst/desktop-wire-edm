import sys
sys.path.insert(0, "project files")
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from render_detail import *

FW, FH = 2600, 1640
fig = plt.figure(figsize=(FW / 100, FH / 100), dpi=100)
fig.patch.set_facecolor("white")

def panel(rect, items, cam, margin=0.04):
    x, y, w, h = rect
    ax = fig.add_axes([x / FW, y / FH, w / FW, h / FH])
    img, px = render(items, cam, int(w), int(h), margin=margin)
    ax.imshow(img, interpolation="bilinear")
    ax.set_xlim(0, w); ax.set_ylim(h, 0); ax.axis("off")
    return ax, px

def title(x, y, text):
    fig.text(x / FW, y / FH, text, fontsize=17, fontweight="bold", color="#1f2933", ha="left", va="bottom")

def lab(ax, px, p, xy, text, color="#1f2933", ha="center", fs=12.5, arrow=True):
    tx, ty = px(p)
    ax.annotate(text, xy=(tx, ty), xytext=xy, textcoords="data", fontsize=fs, color=color, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=color, lw=1.0, shrinkB=2) if arrow else None,
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.88), zorder=5)

def dim(ax, px, a, b, text, off=(0, 0), color="#0b4f8a", fs=13):
    pa = np.array(px(a)) + off; pb = np.array(px(b)) + off
    ax.annotate("", xy=pb, xytext=pa, arrowprops=dict(arrowstyle="<->", color=color, lw=1.4))
    m = (pa + pb) / 2
    horiz = abs(pb[0] - pa[0]) > abs(pb[1] - pa[1])
    ax.text(m[0] + (0 if horiz else 8), m[1] + (-9 if horiz else 0), text, color=color, fontsize=fs, ha="center" if horiz else "left",
            va="bottom" if horiz else "center", rotation=0 if horiz else 90,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))

fig.text(0.5, 0.972, "Wire EDM unified 3-board enclosure: r3_17a base + r3_17b vented lid", fontsize=24, fontweight="bold", ha="center", color="#111")
fig.text(0.5, 0.945, "180.0 x 44.2 x 86.0 mm (X x depth Y x Z).  Logic on the -X (X motor) side, Power in the middle, Uno + CNC Shield on the +X (Y motor) side with USB-B facing up.  Interior views look in from the lid side (+Y), so +X appears on the left.",
         fontsize=13, ha="center", color="#444")

