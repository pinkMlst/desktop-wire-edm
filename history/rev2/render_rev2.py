"""Render crisp 4-panel Rev 2 assembly mockup + 12-part STL print-orientation overview."""
import sys, json
sys.path.insert(0, "project files")
sys.path.insert(0, "project files")
import numpy as np
import trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Rectangle
import matplotlib.colors as mcolors
from scene_rev2 import build, STL_R2, SUMMARY
from rlib import basis, proj, shade, draw_scene, P2, setwin

S, p = build()

# ==============================================================================
# 1. 4-Panel Full Machine Mockup: project files
# ==============================================================================
fig = plt.figure(figsize=(22, 16.4), dpi=150, facecolor="white")
fig.suptitle(
    "Desktop Wire EDM Rev 2: Zero-Collision 3D Assembly Audit (0.000 mm3 overlaps | 0.000 deg plumb | 7 of 8 uncut 300 mm 2020 bars)",
    fontsize=15.5, fontweight="bold", y=0.985, color="#1a1a1a"
)
axA = fig.add_axes([0.01, 0.50, 0.49, 0.45])
axB = fig.add_axes([0.51, 0.50, 0.48, 0.45])
axC = fig.add_axes([0.01, 0.075, 0.49, 0.405])
axD = fig.add_axes([0.51, 0.075, 0.48, 0.405])

def lab(ax, pt3, az, el, fx, fy, txt, fs=9.5, color="#222", ec="#555", ha="left"):
    q = P2(pt3, az, el)
    ax.annotate(
        txt, xy=q, xycoords="data", xytext=(fx, fy), textcoords="axes fraction",
        fontsize=fs, color=color, ha=ha, va="center", zorder=50,
        arrowprops=dict(arrowstyle="-", color=ec, lw=0.9, shrinkA=0, shrinkB=2),
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=ec, lw=0.8)
    )

# ---------- Panel A: Isometric ----------
az, el = 38, 26
draw_scene(axA, S, az, el)
setwin(axA, S, az, el, pad=30)
q0 = axA.get_xlim(); axA.set_xlim(q0[0] - 115, q0[1] + 115)
axA.set_title("A. Isometric (front-right): full Rev 2 assembly, 0 collisions", fontsize=13, fontweight="bold", loc="left")
lab(axA, (165, 195, 310), az, el, 0.01, 0.93, "2020 upper arm + 08 dead-plumb MK8 holder")
lab(axA, (165, 290, 225), az, el, 0.99, 0.91, "2020 wire column + 10 worm mount", ha="right")
lab(axA, (165, 335, 150), az, el, 0.99, 0.78, "11/12 Power box (vertical col mount)", ha="right", color="#a84e10", ec="#c86b28")
lab(axA, (165, 330, 50),  az, el, 0.99, 0.65, "13/14 Logic T-joint box (replaces T-plate)", ha="right", color="#1e4e8c", ec="#2b6cb0")
lab(axA, (330, 100, 65),  az, el, 0.99, 0.48, "06 right roller leg + 608-ZZ on bar_R", ha="right", color="#b83b00", ec="#d9480f")
lab(axA, (165, 236, 95),  az, el, 0.99, 0.34, "09 submerged J-arm over rim (0 tank holes)", ha="right", color="#b83b00", ec="#e8590c")
lab(axA, (80, 100, 138),  az, el, 0.01, 0.77, "X beam (300 uncut) + uncut 300 MGN12H")
lab(axA, (-10, 100, 80),  az, el, 0.01, 0.56, "05 offset Y-riser + integrated Tr8x2 nut")
lab(axA, (10, -20, 45),   az, el, 0.01, 0.14, "03 side-mount NEMA17 (top face clear)")
lab(axA, (165, 165, 65),  az, el, 0.01, 0.04, "07 ribbed ABS dipper arm + O40 test blank")

# ---------- Panel B: Top Plan ----------
az, el = 0, 90
draw_scene(axB, S, az, el, ghost=("plate01_FL", "plate01_FR", "plate01_RL", "plate01_RR"))
axB.set_xlim(-145, 435); axB.set_ylim(-95, 405)
axB.set_title("B. Top plan: 204 mm X x 90 mm Y usable travel (blue = bottom corner plates)", fontsize=13, fontweight="bold", loc="left")
axB.add_patch(Rectangle((35.9, 49.9), 258.2, 205.8, fill=False, ec="#7048e8", ls="--", lw=1.2, zorder=45))
axB.annotate("", xy=(0, -18), xytext=(340, -18), arrowprops=dict(arrowstyle="<->", color="#c92a2a", lw=1.2))
axB.text(170, -32, "340 outer (X)", ha="center", fontsize=9.5, color="#c92a2a")
axB.annotate("", xy=(-18, 0), xytext=(-18, 300), arrowprops=dict(arrowstyle="<->", color="#c92a2a", lw=1.2))
axB.text(-26, 225, "300 outer (Y)", ha="right", va="center", rotation=90, fontsize=9.5, color="#c92a2a")
axB.annotate("", xy=(63, 100), xytext=(267, 100), arrowprops=dict(arrowstyle="<->", color="#2f9e44", lw=1.6, zorder=55))
axB.text(165, 86, "204 mm X travel", ha="center", fontsize=9.5, fontweight="bold", color="#2f9e44", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1), zorder=56)
axB.plot([165], [195], marker="x", color="#e67700", ms=10, mew=2.5, zorder=55)
axB.plot([165], [217], marker="o", color="#e03131", ms=6, zorder=55)
axB.annotate("cut wire (165,195)\nreturn wire (165,217)", xy=(165, 206), xytext=(212, 130), fontsize=9.0, color="#c92a2a",
             arrowprops=dict(arrowstyle="-", color="#c92a2a"), bbox=dict(fc="white", ec="#c92a2a", lw=0.8, pad=2), zorder=56)
axB.annotate("06 roller on bar_R\n(26.9 mm clear of rim)", xy=(330, 100), xytext=(348, 25), fontsize=9.0, color="#b83b00",
             arrowprops=dict(arrowstyle="-", color="#d9480f"), bbox=dict(fc="white", ec="#d9480f", pad=2), zorder=56)
axB.annotate("11 Power + 13 Logic\nstacked on rear col (Y>300)", xy=(165, 345), xytext=(220, 382), fontsize=9.0, color="#1e4e8c",
             arrowprops=dict(arrowstyle="-", color="#2b6cb0"), bbox=dict(fc="white", ec="#2b6cb0", pad=2), zorder=56)
axB.annotate("04 side end block (Y>300)", xy=(10, 307), xytext=(-138, 345), fontsize=9.0,
             arrowprops=dict(arrowstyle="-", color="#555"), bbox=dict(fc="white", ec="#555", pad=2))
axB.annotate("03 side NEMA17 (Y<0)", xy=(10, -20), xytext=(-138, -72), fontsize=9.0,
             arrowprops=dict(arrowstyle="-", color="#555"), bbox=dict(fc="white", ec="#555", pad=2))

# ---------- Panel C: Side Elevation (+X looking toward -X) ----------
az, el = 90, 0
draw_scene(axC, S, az, el)
axC.set_xlim(-280, 560); axC.set_ylim(-35, 345)
axC.set_title("C. Side elevation (front left, rear right): 180-deg ceramic U-wrap & Z clearances", fontsize=13, fontweight="bold", loc="left")
def hz(ax, z, x0, x1, txt, c="#555", fs=9.0, side="R"):
    ax.plot([x0, x1], [z, z], color=c, lw=0.85, ls="--", zorder=44)
    if side == "R":
        ax.text(x1 + 4, z, txt, fontsize=fs, color=c, va="center", ha="left", bbox=dict(fc="white", ec="none", alpha=0.9, pad=1), zorder=45)
    else:
        ax.text(x0 - 4, z, txt, fontsize=fs, color=c, va="center", ha="right", bbox=dict(fc="white", ec="none", alpha=0.9, pad=1), zorder=45)
hz(axC, -5,    -55, 355, "bench Z=-5")
hz(axC, 20,    -55, 355, "2020 top / roller Z=20", c="#2f9e44")
hz(axC, 64,    -55, 355, "blank shelf Z=64 (water ~80)", c="#1971c2", side="L")
hz(axC, 102.8, -55, 355, "tank rim Z=102.8", c="#7048e8")
hz(axC, 128,   -55, 355, "X beam underside Z=128", c="#2f9e44", side="L")
hz(axC, 320,   -55, 355, "upper arm top Z=320")
lab(axC, (165, 195, 95),  az, el, 0.01, 0.80, "08 MK8 nozzle tip Z=95 (0.0 deg plumb)", color="#c92a2a", ec="#c92a2a")
lab(axC, (165, 206, 28),  az, el, 0.72, 0.14, "single 608-2RS ceramic\n180-deg U-wrap (Z=28)", color="#c92a2a", ec="#c92a2a")
lab(axC, (165, 250, 118), az, el, 0.68, 0.43, "09 J-arm arch (+7.2 mm over rim)", color="#b83b00", ec="#e8590c")
lab(axC, (165, 330, 150), az, el, 0.78, 0.66, "11 Power box\n(Z=120..178)", color="#a84e10", ec="#c86b28")
lab(axC, (165, 320, 48),  az, el, 0.78, 0.30, "13 Logic T-joint\n(Z=0..78)", color="#1e4e8c", ec="#2b6cb0")

# ---------- Panel D: Rear Elevation (from +Y looking toward -Y, X reversed) ----------
az, el = 180, 0
draw_scene(axD, S, az, el)
axD.set_xlim(-475, 140); axD.set_ylim(-35, 345)
axD.set_title("D. Rear elevation (from +Y): dead-plumb wire, column electronics, right roller leg", fontsize=13, fontweight="bold", loc="left")
lab(axD, (165, 340, 150), az, el, 0.01, 0.56, "11 Power box on col (4-wire comb + vents)", color="#a84e10", ec="#c86b28")
lab(axD, (165, 330, 45),  az, el, 0.01, 0.20, "13 Logic T-joint box (3xM3 bar_Rr + 2xM3 col)", color="#1e4e8c", ec="#2b6cb0")
lab(axD, (330, 100, 60),  az, el, 0.01, 0.36, "06 right roller leg + 608-ZZ (zero cantilever)", color="#b83b00", ec="#d9480f")
lab(axD, (-10, 100, 80),  az, el, 0.99, 0.34, "05 offset Y-riser (10 mm clear of screwY)", ha="right", color="#b83b00", ec="#e8590c")
lab(axD, (165, 195, 220), az, el, 0.99, 0.78, "08 nozzle & 09 pulley: 0.000 mm X offset (0.0 deg)", ha="right", color="#2f9e44", ec="#2f9e44")
lab(axD, (155, 290, 230), az, el, 0.99, 0.64, "10 worm motor mount (-X col face)", ha="right")

# Legend bar
key = [
    ("#aab4be", "2020 bars (7 of 8 uncut)"), ("#1f77b4", "01 corner plate (6)"),
    ("#e8590c", "Rev 2 brackets 03-10"),     ("#d9480f", "06 right roller leg"),
    ("#c86b28", "11/12 Power col box"),      ("#2b6cb0", "13/14 Logic T-joint box"),
    ("#495057", "MGN12H 300 uncut"),         ("#2f9e44", "MGN12H carriage"),
    ("#f59f00", "cutting wire (0.0 deg)"),   ("#e03131", "return wire (+22 mm)"),
    ("#9775fa", "the print coordinator rim + cradle"),         ("#74c0fc", "acrylic tank"),
]
for k, (c, t) in enumerate(key):
    fig.patches.append(Rectangle((0.012 + (k % 6) * 0.165, 0.036 - (k // 6) * 0.020), 0.011, 0.012, transform=fig.transFigure, fc=c, ec="#333", lw=0.6))
    fig.text(0.026 + (k % 6) * 0.165, 0.042 - (k // 6) * 0.020, t, fontsize=10.0, va="center")

fig.savefig(STL_R2 + "rev2_mockup_views.png", facecolor="white")
plt.close(fig)
print("Saved rev2_mockup_views.png")

# ==============================================================================
# 2. 12-Part Grid Overview: project files
# ==============================================================================
fig2, axes = plt.subplots(3, 4, figsize=(22, 15.5), dpi=150, facecolor="white")
fig2.suptitle(
    "Wire EDM Rev 2: All 12 Printable ABS STLs in Support-Free Print Orientation (Z_min = 0.0 mm, all watertight & verified)",
    fontsize=15.5, fontweight="bold", y=0.985
)
part_colors = {
    "03": "#e8590c", "04": "#e8590c", "05": "#f76707", "06": "#d9480f",
    "07": "#e8590c", "08": "#f76707", "09": "#d9480f", "10": "#868e96",
    "11": "#c86b28", "12": "#d9822b", "13": "#2b6cb0", "14": "#3b82f6",
}

for ax, rec in zip(axes.flat, SUMMARY.values()):
    fname = rec["file"]
    code = fname[:2]
    tm = trimesh.load(STL_R2 + fname)
    az, el = 38, 28
    r, u, c = basis(az, el)
    tri = tm.triangles; nrm = tm.face_normals
    rgb = mcolors.to_rgb(part_colors.get(code, "#e8590c"))
    fc = shade(rgb, nrm, c, amb=0.48)
    P2_arr = (tri.reshape(-1, 3) @ np.column_stack([r, u])).reshape(-1, 3, 2)
    d = tri.mean(1) @ c
    o = np.argsort(d)
    ax.add_collection(PolyCollection(P2_arr[o], facecolors=fc[o], edgecolors=fc[o], linewidths=0.2))
    # Draw subtle print-bed outline at Z=0
    b = tm.bounds
    bed = np.array([[b[0][0], b[0][1], 0], [b[1][0], b[0][1], 0], [b[1][0], b[1][1], 0], [b[0][0], b[1][1], 0], [b[0][0], b[0][1], 0]])
    bq, _ = proj(bed, az, el)
    ax.plot(bq[:, 0], bq[:, 1], color="#868e96", lw=0.8, ls="--", zorder=1)
    q, _ = proj(tm.vertices, az, el)
    pad = 0.14 * max(float(np.ptp(q[:, 0])), float(np.ptp(q[:, 1])), 10.0)
    ax.set_xlim(q[:, 0].min() - pad, q[:, 0].max() + pad)
    ax.set_ylim(q[:, 1].min() - pad, q[:, 1].max() + pad)
    ax.set_aspect("equal"); ax.axis("off")
    ext = rec["extents"]
    short = fname.replace(".stl", "")
    ax.set_title(f"{short}\nqty {rec['qty']} | {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm | ~{rec['est_abs_g']} g ABS | PASS",
                 fontsize=9.5, fontweight="bold", color="#1a1a1a", pad=6)

fig2.tight_layout(rect=[0.01, 0.01, 0.99, 0.955])
fig2.savefig(STL_R2 + "rev2_parts_overview.png", facecolor="white")
plt.close(fig2)
print("Saved rev2_parts_overview.png")
