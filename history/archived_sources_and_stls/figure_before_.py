import sys
sys.path.insert(0, "project files")
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from render_detail import *

FW, FH = 2600, 1640
fig = plt.figure(figsize=(FW / 100, FH / 100), dpi=100)
fig.patch.set_facecolor("white")
BP = np.array([[x, y, z] for x in (60, 240) for y in (340, 384.2) for z in (62, 148)], float)

def panel(rect, items, cam, margin=0.04):
    x, y, w, h = rect
    ax = fig.add_axes([x / FW, y / FH, w / FW, h / FH])
    img, px = render(items, cam, int(w), int(h), margin=margin, bounds_pts=BP)
    ax.imshow(img, interpolation="bilinear")
    ax.set_xlim(0, w); ax.set_ylim(h, 0); ax.axis("off"); ax.set_clip_on(False)
    return ax, px

def title(x, y, text):
    fig.text(x / FW, y / FH, text, fontsize=17, fontweight="bold", color="#1f2933", ha="left", va="bottom")

def lab(ax, px, p, xy, text, color="#1f2933", ha="center", fs=12.5):
    tx, ty = px(p)
    ax.annotate(text, xy=(tx, ty), xytext=xy, textcoords="data", fontsize=fs, color=color, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=color, lw=1.0, shrinkA=4, shrinkB=2),
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.9), zorder=5)

def dimline(ax, a, b, text, color="#0b4f8a", fs=13, toff=(0, -10), rot=0, ha="center", va="bottom"):
    a = np.array(a, float); b = np.array(b, float)
    ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<->", color=color, lw=1.4))
    m = (a + b) / 2
    ax.text(m[0] + toff[0], m[1] + toff[1], text, color=color, fontsize=fs, ha=ha, va=va, rotation=rot,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))

fig.text(0.5, 0.972, "Wire EDM unified 3-board enclosure: r3_17a base + r3_17b vented lid", fontsize=24, fontweight="bold", ha="center", color="#111")
fig.text(0.5, 0.945, "180.0 x 44.2 x 86.0 mm (X x depth Y x Z).  Logic on the -X (X motor) side, Power in the middle, Uno + CNC Shield on the +X (Y motor) side with USB-B facing up.",
         fontsize=13, ha="center", color="#444")
fig.text(0.5, 0.925, "Interior views (1 and 2) look in from the lid side (+Y), so +X appears on the left.  Boards are simplified models placed to the enclosure's standoffs and port positions.",
         fontsize=12, ha="center", color="#666")

# ---------------- Panel 1 ----------------
title(40, 1440, "1   Interior, lid off, boards installed")
ax, px = panel((20, 760, 1260, 670), items_base() + items_boards(), Cam((0.62, 1.0, 0.62)), margin=0.15)
lab(ax, px, (194.24, 376, 147), (470, 40), "USB-B window, top wall\n20.0 wide, open down to Y 349", color="#b02a2a")
lab(ax, px, (150, 377, 147), (760, 40), "Carriage harness exit (top):\ntake-up 12 V + nozzle (-)", color="#2b6a2b")
lab(ax, px, (70, 377, 147), (1060, 40), "X stepper 4-core\nexit (top)", color="#2b6a2b")
lab(ax, px, (90, 352, 110), (1120, 250), "Logic: perfboard 50 x 70\n+ Raspberry Pi Pico\nX motor side (-X)", color="#1f6f4a")
lab(ax, px, (60, 362, 136.8), (1130, 420), "Pico micro-USB\ncable exit (-X wall)", color="#2b6a2b")
lab(ax, px, (147, 372, 118), (640, 640), "Power: perfboard 50 x 70\n2 film caps, IRFP250N + heatsink", color="#9a4f12")
lab(ax, px, (118.6, 381.4, 100), (930, 640), "2.4 mm partition A\n(logic | power)", color="#7a3e12")
lab(ax, px, (175.6, 381.4, 100), (400, 640), "2.4 mm partition B\n(power | Uno)", color="#7a3e12")
lab(ax, px, (206, 372, 105), (150, 600), "Uno + CNC Shield V3\nY motor side (+X), USB-B up", color="#0b5d6b")
lab(ax, px, (240, 375, 124), (110, 330), "Y stepper 4-core\nexit (+X wall)", color="#2b6a2b")
lab(ax, px, (234.2, 381.4, 141.4), (150, 120), "Lid screw bosses\n4 x M3, top band", color="#6b2d7a")
lab(ax, px, (170, 376, 62.5), (150, 470), "Bottom exits:\nworkpiece (+), 60 V DROK,\n12 V adapter, DI pump", color="#2b6a2b")

# ---------------- Panel 2 ----------------
title(1340, 1440, "2   Empty shell interior, lid off, boards removed")
ax, px = panel((1320, 760, 1260, 670), items_base(), Cam((-0.45, 1.0, 0.55)), margin=0.16)
lab(ax, px, (85, 343.2, 118), (1080, 40), "Left column slots, X 85\n3.4 x 9.4 (+-3.0 mm X)", color="#0b4f8a")
lab(ax, px, (112, 349.2, 134.5), (800, 40), "Logic / Power standoffs\ndia 6.0 x 6.0, pilot dia 2.75", color="#7a3e12")
lab(ax, px, (181.54, 349.2, 121.34), (520, 40), "Uno standoffs at the 4\nofficial mounting holes", color="#7a3e12")
lab(ax, px, (215, 343.2, 118), (150, 120), "Right column slots, X 215\nZ 76 and Z 118", color="#0b4f8a")
lab(ax, px, (60, 362, 136.8), (1130, 330), "Pico USB exit\n14 wide, to Y 349", color="#2b6a2b")
lab(ax, px, (70, 377, 147), (1130, 180), "X stepper exit", color="#2b6a2b")
lab(ax, px, (240, 375, 124), (110, 200), "Y stepper exit\n9 wide", color="#2b6a2b")
lab(ax, px, (194.24, 374, 147), (300, 40), "USB-B window", color="#b02a2a")
lab(ax, px, (147, 381.4, 141.4), (560, 630), "Lid screw bosses dia 6.0\npilot dia 2.6, 10 deep", color="#6b2d7a")
lab(ax, px, (118.6, 376, 118), (880, 630), "Jumper notch, partition A\n8 wide, 12 deep", color="#7a3e12")
lab(ax, px, (175.6, 376, 128), (300, 630), "Jumper notch, partition B\n8 wide, 12 deep", color="#7a3e12")
lab(ax, px, (124, 376, 62.5), (1120, 560), "Bottom exits", color="#2b6a2b")

# ---------------- Panel 3 ----------------
title(40, 690, "3   Exterior, lid on")
ax, px = panel((20, 20, 1260, 660), items_base() + items_lid(), Cam((0.65, 1.0, 0.55)), margin=0.19)
lab(ax, px, (147, 384.2, 105), (800, 600), "6 vents over Power bay\n2.8 wide x 42 tall", color="#7a3e12")
lab(ax, px, (203, 384.2, 104), (520, 620), "3 vents over Uno bay\n(A4988 heatsinks)", color="#7a3e12")
lab(ax, px, (194.24, 378, 148), (300, 40), "USB-B plug in from above", color="#b02a2a")
lab(ax, px, (150, 377, 148), (700, 40), "Carriage harness exit (top)", color="#2b6a2b")
lab(ax, px, (70, 377, 147), (1060, 40), "X stepper exit (top)", color="#2b6a2b")
lab(ax, px, (240, 375, 124), (110, 300), "Y stepper exit\n(+X wall)", color="#2b6a2b")
lab(ax, px, (234.2, 384.2, 141.4), (130, 150), "4 x M3 lid screws\nalong the top band", color="#6b2d7a")
lab(ax, px, (60, 362, 136.8), (1120, 250), "Pico micro-USB exit\n(-X wall)", color="#2b6a2b")
lab(ax, px, (170, 376, 62), (1080, 600), "Bottom exits under\nthe lid edge", color="#2b6a2b")
# dimensions
tl = np.array(px((60, 384.2, 148))); tr = np.array(px((240, 384.2, 148)))
dimline(ax, tl + (0, -42), tr + (0, -42), "180.0 wide (X)", toff=(150, -34))
for p in (tl, tr):
    ax.plot([p[0], p[0]], [p[1] - 4, p[1] - 48], color="#0b4f8a", lw=0.8)
hb = np.array(px((240, 384.2, 62))); ht = np.array(px((240, 384.2, 148)))
dimline(ax, hb + (-48, 0), ht + (-48, 0), "86.0 tall (Z)", toff=(-10, 0), rot=90, ha="center", va="bottom")
for p in (hb, ht):
    ax.plot([p[0] - 4, p[0] - 54], [p[1], p[1]], color="#0b4f8a", lw=0.8)
d0 = np.array(px((60, 340, 62))); d1 = np.array(px((60, 384.2, 62)))
dimline(ax, d0 + (0, 46), d1 + (0, 46), "44.2 deep (Y)", toff=(0, 22), va="top")
for p in (d0, d1):
    ax.plot([p[0], p[0]], [p[1] + 4, p[1] + 52], color="#0b4f8a", lw=0.8)

# ---------------- Panel 4 ----------------
title(1340, 690, "4   Rear mounting face, with top and bottom cutout strips")
ax, px = panel((1330, 190, 760, 480), items_base() + items_lid(), Cam((0.0, -1.0, 0.0)), margin=0.14)
s = px((85, 340, 118)); 
lab(ax, px, (85, 340, 118), (150, 40), "Left column slots, X 85", color="#0b4f8a")
lab(ax, px, (215, 340, 118), (610, 40), "Right column slots, X 215", color="#0b4f8a")
a = np.array(px((85, 340, 97))); b = np.array(px((215, 340, 97)))
dimline(ax, a, b, "110.0 column gap", toff=(0, -8))
bl = np.array(px((60, 340, 62))); br = np.array(px((240, 340, 62)))
dimline(ax, bl + (0, 36), br + (0, 36), "180.0 wide", toff=(0, 20), va="top")
for p in (bl, br):
    ax.plot([p[0], p[0]], [p[1] + 3, p[1] + 42], color="#0b4f8a", lw=0.8)
lab(ax, px, (85, 340, 76), (60, 330), "Z 76", color="#0b4f8a", ha="left")
lab(ax, px, (215, 340, 76), (700, 330), "Z 76", color="#0b4f8a", ha="right")

axt, pxt = panel((2110, 450, 470, 180), items_base() + items_lid(), Cam((0.0, 0.0, 1.0), (0, 1, 0)), margin=0.05)
axt.text(-10, 90, "Top wall\n(+Z), lid\nat top", fontsize=12, ha="right", va="center", color="#1f2933")
lab(axt, pxt, (70, 377, 148), (pxt((70, 377, 148))[0], -22), "X stepper", color="#2b6a2b", fs=11)
lab(axt, pxt, (150, 377, 148), (pxt((150, 377, 148))[0], -22), "Carriage harness", color="#2b6a2b", fs=11)
lab(axt, pxt, (194.24, 372, 148), (pxt((194.24, 372, 148))[0] + 20, -22), "USB-B", color="#b02a2a", fs=11)

axb, pxb = panel((2110, 175, 470, 180), items_base() + items_lid(), Cam((0.0, 0.0, -1.0), (0, -1, 0)), margin=0.05)
axb.text(-10, 90, "Bottom wall\n(-Z), lid\nat bottom", fontsize=12, ha="right", va="center", color="#1f2933")
lab(axb, pxb, (124, 375, 62), (pxb((124, 375, 62))[0] - 30, 205), "Workpiece (+)", color="#2b6a2b", fs=11)
lab(axb, pxb, (147, 375, 62), (pxb((147, 375, 62))[0] + 5, -22), "60 V DROK", color="#2b6a2b", fs=11)
lab(axb, pxb, (196, 375, 62), (pxb((196, 375, 62))[0] - 10, 205), "12 V adapter", color="#2b6a2b", fs=11)
lab(axb, pxb, (214, 375, 62), (pxb((214, 375, 62))[0] + 30, -22), "DI pump", color="#2b6a2b", fs=11)

fig.text(1330 / FW, 30 / FH, "Rear face sits on the backs of both columns (Y 340). Slot centres match the column centres X 85 and 215 (110 mm gap, 75 mm from the frame edges);\nthe +-3 mm slots also cover 76 to 77 mm from the edges. Side exits: Pico micro-USB on the -X wall (Z 122 to 134), Y stepper on the +X wall (Z 119.5 to 128.5).\nAll wall openings are notches open to the rim and closed by the lid. Print the base back-down and the lid outer-face-down, in ABS.",
         fontsize=11.5, ha="left", va="bottom", color="#333")

fig.savefig(E.OUTD + "unified_enclosure_detailed.png", dpi=100)
print("saved")
