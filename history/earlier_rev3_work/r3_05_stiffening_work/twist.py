import sys
sys.path.insert(0, "project files"); sys.path.insert(0, "project files")
import numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Arc
import scene_rev3 as S
from r3_lib import to_tm
from render_detail import render, Cam
sc = S.build("plate")
def T(n): return to_tm(sc[n].man)
def crop(m, lo, hi):
    b = trimesh.creation.box(extents=np.array(hi) - np.array(lo)); b.apply_translation((np.array(hi) + np.array(lo)) / 2)
    return trimesh.boolean.intersection([m, b])
RED, BLUE, PUR = "#e03131", "#1864ab", "#862e9c"

fig = plt.figure(figsize=(24, 13), dpi=110)
fig.suptitle("Driven side r3_05: where the flexion force comes from and which way the drop leg twists", fontsize=20, fontweight="bold", y=0.975)
gs = fig.add_gridspec(1, 2, width_ratios=[1.15, 1.0], left=0.015, right=0.99, top=0.92, bottom=0.02, wspace=0.04)
ax1 = fig.add_subplot(gs[0]); ax2 = fig.add_subplot(gs[1])

# ---------------- Panel 1: top-down ----------------
W1, H1 = 1500, 1300
items1 = [(T("utable"), "#ced4da"), (T("p05"), "#d9480f"), (T("p06"), "#d9480f"), (T("p05b"), "#d9a441"),
          (crop(T("screwY"), [286, 20, 41], [294, 320, 49]), "#868e96"),
          (crop(T("railY"), [284, 20, 20], [296, 320, 28]), "#495057"),
          (crop(T("bar_L"), [0, 20, 0], [20, 320, 20]), "#aab4be")]
img1, px1 = render(items1, Cam((0, 0, 1), up=(0, 1, 0)), W1, H1, margin=0.17)
ax1.imshow(img1); ax1.set_xticks([]); ax1.set_yticks([])
ax1.set_title("1. Top-down view, looking -Z  (+Y up, +X right)", fontsize=16, fontweight="bold")
def P(x, y, z=60): return np.array(px1([x, y, z]))

# F_drive at X 290 driving -Y, arrow beside the screw on the outboard side
a = P(290, 126); b = P(290, 96)
ax1.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=36, lw=5, color=RED, zorder=5))
t = P(296, 80); ax1.text(t[0] + 10, t[1], "$F_{drive}$: leadscrew\ndrives -Y at X 290", ha="left", va="top", fontsize=13.5, fontweight="bold", color=RED)
# F_drag at X 10
a = P(10, 200); b = P(10, 232)
ax1.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=36, lw=5, color=BLUE, zorder=5))
t = P(-30, 238); ax1.text(t[0], t[1] - 8, "$F_{drag}$: idler drag\nholds back at X 10", ha="center", va="bottom", fontsize=13.5, fontweight="bold", color=BLUE)
# lever arm
a = P(10, 112); b = P(290, 112)
ax1.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="<->", lw=2.2, color="#212529"))
m = P(150, 112); ax1.text(m[0], m[1] + 8, "280 mm lever arm (X 10 to X 290)", ha="center", va="top", fontsize=13.5, fontweight="bold",
                          bbox=dict(fc="white", ec="none", alpha=0.9, pad=2))
# clockwise Tz arc around the r3_05 drop leg
c = P(238.8, 159.75)
R = abs(P(238.8 + 30, 159.75)[0] - c[0])
ax1.add_patch(Arc((c[0], c[1]), 2 * R, 2 * R, theta1=215, theta2=485, lw=5.5, color=RED, zorder=6))
th = np.radians(215); tip = c + R * np.array([np.cos(th), -np.sin(th)])
th2 = np.radians(226); prev = c + R * np.array([np.cos(th2), -np.sin(th2)])
ax1.add_patch(FancyArrowPatch(prev, tip, arrowstyle="-|>", mutation_scale=38, lw=5.5, color=RED, zorder=6))
anchor = c + R * np.array([np.cos(np.radians(135)), -np.sin(np.radians(135))])
tx = P(150, 262)
ax1.annotate("$T_z$: clockwise yaw twist of the\nr3_05 drop leg about Z (driving -Y;\nreverses to counter-clockwise on +Y)", xy=anchor, xytext=(tx[0] + 40, tx[1]),
             fontsize=13.5, fontweight="bold", color=RED, ha="center", va="bottom",
             arrowprops=dict(arrowstyle="-", lw=1.8, color=RED), bbox=dict(fc="white", ec=RED, lw=1.2, pad=4))
for (x, y, s, col) in [(270, 160, "r3_05\n(driven)", "white"), (30, 160, "r3_06\n(idler)", "white"), (150, 160, "r3_07 U-table", "#212529")]:
    p = P(x, y); ax1.text(p[0], p[1], s, ha="center", va="center", fontsize=12.5, fontweight="bold", color=col)
ax1.text(0.5, 0.02, "Thin blade torsion J ~ b * t^3 (7 -> 10 mm = 2.9x stiffer)", transform=ax1.transAxes, ha="center", va="bottom",
         fontsize=16, fontweight="bold", color=RED, bbox=dict(fc="#fff5f5", ec=RED, lw=1.5, pad=6))
for s in ax1.spines.values(): s.set_color("#adb5bd")

# ---------------- Panel 2 ----------------
W2, H2 = 1400, 1300
tank = crop(T("tank"), [236, 110, -3], [252, 215, 101])
rim = crop(T("tank_rim"), [236, 110, 80], [254, 215, 103])
utable = crop(T("utable"), [215, 98.75, 33], [243.8, 218.75, 41])
items2 = [(T("p05"), "#d9480f"), (T("p05b"), "#d9a441"), (tank, "#a5d8ff"), (rim, "#d0bfff"), (utable, "#ced4da"),
          (T("carY"), "#2f9e44"), (crop(T("railY"), [284, 100, 20], [296, 215, 28]), "#495057")]
img2, px2 = render(items2, Cam((-1.0, 1.0, 0.6)), W2, H2, margin=0.25)
ax2.imshow(img2); ax2.set_xticks([]); ax2.set_yticks([])
ax2.set_title("2. Isometric, rear-inboard: the three loads on the r3_05 drop leg", fontsize=16, fontweight="bold")
def Q(x, y, z): return np.array(px2([x, y, z]))

# 1. Tz ring around the drop leg at Z 86
cc = Q(238.8, 159.75, 86)
ex = Q(254.8, 159.75, 86) - cc
ey = Q(238.8, 175.75, 86) - cc
angs = np.linspace(np.radians(-30), np.radians(240), 90)
pts = np.array([cc + np.cos(t) * ex + np.sin(t) * ey for t in angs])
ax2.plot(pts[:, 0], pts[:, 1], color=RED, lw=5.5, zorder=6, solid_capstyle="round")
ax2.add_patch(FancyArrowPatch(pts[-5], pts[-1], arrowstyle="-|>", mutation_scale=38, lw=5.5, color=RED, zorder=7))
top = pts[np.argmin(pts[:, 1])]
ax2.annotate("1. $T_z$ yaw torsion about Z\n(primary cause of the\n2 to 3 mm idler lag)", xy=top, xytext=(top[0] - 330, top[1] - 150),
             fontsize=13.5, fontweight="bold", color=RED, ha="center", va="bottom",
             arrowprops=dict(arrowstyle="-", lw=1.8, color=RED), bbox=dict(fc="white", ec=RED, lw=1.2, pad=4))
# 3. W_table downward, on the inboard face of the drop leg near the seat
w0 = Q(233.8, 170.0, 68); w1 = Q(233.8, 170.0, 43)
ax2.add_patch(FancyArrowPatch(w0, w1, arrowstyle="-|>", mutation_scale=36, lw=5, color=PUR, zorder=7))
ax2.annotate("3. $W_{table}$ down at the U-table seat (X 240):\ncantilevered table weight makes an\narch-opening roll $M_y$, braced by\nthe 3 mm top haunches", xy=w0, xytext=(w0[0] + 300, w0[1] - 250),
             fontsize=13.5, fontweight="bold", color=PUR, ha="center", va="bottom",
             arrowprops=dict(arrowstyle="-", lw=1.8, color=PUR), bbox=dict(fc="white", ec=PUR, lw=1.2, pad=4))
# 2. F_drag fore/aft at bottom of drop leg
s0 = Q(233.8, 160, 44); s1 = Q(233.8, 136, 44)
ax2.add_patch(FancyArrowPatch(s0, s1, arrowstyle="-|>", mutation_scale=36, lw=5, color=BLUE, zorder=7))
ax2.annotate("2. $F_{drag}$ fore/aft (-Y shown):\nY-bending of the 65 mm drop leg\n(Z 106 down to Z 41)", xy=(s0 + s1) / 2, xytext=(s1[0] - 260, s1[1] + 190),
             fontsize=13.5, fontweight="bold", color=BLUE, ha="center", va="top",
             arrowprops=dict(arrowstyle="-", lw=1.8, color=BLUE), bbox=dict(fc="white", ec=BLUE, lw=1.2, pad=4))
for s in ax2.spines.values(): s.set_color("#adb5bd")
plt.savefig("project files")
print("saved")
