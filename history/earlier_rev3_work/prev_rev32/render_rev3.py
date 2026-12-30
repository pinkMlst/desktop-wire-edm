import sys, math
sys.path.insert(0, "project files")
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Rectangle
from matplotlib.collections import PolyCollection
import shapely
from shapely.geometry import Polygon, box as sbox, MultiPolygon
from shapely.ops import unary_union
import scene_rev3 as sc
import cables_rev3 as cb
from r3_lib import *

S = sc.build("plate")
names = [n for n in S if not n.startswith("_")]
meshes = {n: to_tm(S[n].man) for n in names}
def proj(tm, ax):  # ax: tuple of two axes indices
    tri = tm.triangles[:, :, list(ax)]
    polys = shapely.polygons(tri)
    polys = polys[shapely.area(polys) > 1e-6]
    return unary_union(polys) if len(polys) else None
def section(tm, axis, val):
    other = [i for i in range(3) if i != axis]
    n = [0, 0, 0]; n[axis] = 1; o = [0, 0, 0]; o[axis] = val
    sec = tm.section(plane_origin=o, plane_normal=n)
    if sec is None: return None
    try:
        p2, T = sec.to_2D()
    except Exception:
        return None
    return sec
def draw_geom(ax, g, fc, ec="#222", alpha=1.0, lw=0.35, z=1):
    if g is None or g.is_empty: return
    geoms = g.geoms if hasattr(g, "geoms") else [g]
    for p in geoms:
        if p.geom_type != "Polygon": continue
        patch = MPoly(np.asarray(p.exterior.coords), closed=True, fc=fc, ec=ec, alpha=alpha, lw=lw, zorder=z)
        ax.add_patch(patch)
        for h in p.interiors:
            ax.add_patch(MPoly(np.asarray(h.coords), closed=True, fc="white", ec=ec, alpha=1.0, lw=lw, zorder=z + 0.01))

def cut_poly(tm, axis, val):
    """filled cross-section polygons at plane axis=val, returned in the remaining two coords (ordered ascending axis idx)"""
    other = [i for i in range(3) if i != axis]
    n = np.zeros(3); n[axis] = 1; o = np.zeros(3); o[axis] = val
    sec = tm.section(plane_origin=o, plane_normal=n)
    if sec is None: return None
    polys = []
    for ent in sec.discrete:
        pts = np.asarray(ent)[:, other]
        if len(pts) >= 4 and np.allclose(ent[0], ent[-1]):
            pg = Polygon(pts)
            if pg.is_valid and pg.area > 0.05: polys.append(pg)
            else:
                pg = pg.buffer(0)
                if pg.area > 0.05: polys.append(pg)
    if not polys: return None
    # even-odd combine (holes)
    res = None
    for pg in sorted(polys, key=lambda q: -q.area):
        res = pg if res is None else res.symmetric_difference(pg)
    return res

fig = plt.figure(figsize=(21, 11), dpi=190, facecolor="white")
axs = fig.add_axes([0.03, 0.08, 0.47, 0.82]); axp = fig.add_axes([0.53, 0.08, 0.44, 0.82])
col = lambda n: S[n].color
# ---------- SIDE (Y-Z), section at wire plane X=165 + faint projections of everything else ----------
order = sorted(names, key=lambda n: (S[n].kind == "tank", S[n].kind != "bar"))
for n in names:
    if S[n].kind in ("wire",): continue
    g = proj(meshes[n], (1, 2))
    if S[n].kind == "tank": draw_geom(axs, g, "#cfe8fb", "#7aa7c7", 0.35, 0.4, 0.5)
    else: draw_geom(axs, g, "#e9ecef", "#adb5bd", 0.45, 0.25, 0.6)
for n in names:
    if S[n].kind in ("wire", "tank"): continue
    g = cut_poly(meshes[n], 0, 150.0)
    if g is None: continue
    c = col(n)
    draw_geom(axs, g, c, "#111", 0.95, 0.4, 3)
# water level + tank wall
axs.add_patch(Rectangle((43.2, 0.6), 245.2, 90, fc="#a5d8ff", ec="none", alpha=0.25, zorder=0.4))
# wires
for n in ("wire_cut", "wire_return", "wire_sup_static", "wire_sup_carr"):
    tm = meshes[n]; g = proj(tm, (1, 2)); draw_geom(axs, g, "#e03131" if n == "wire_return" else "#f08c00", "none", 1.0, 0.1, 4)
CC = {c["n"]: ("#343a40" if c["cols"][0] in ("#212529",) else c["cols"][0]) for c in cb.cables()}
def cab_line(ax, ix, iy, xw, yt, lw, alpha, ls="-", only=None):
    for c in cb.cables():
        if only and c["n"] not in only: continue
        if c["n"].startswith("st_"): continue
        if ix == 1 and iy == 2 and c["n"] in ("mot_y", "v12_pump"): continue
        pp = np.array(cb.centerline(c, xw, yt)[0]); ax.plot(pp[:, ix], pp[:, iy], color=CC[c["n"]], lw=lw, alpha=alpha, ls=ls, zorder=30, solid_capstyle="round")
cab_line(axs, 1, 2, XC, YT_NOM, 2.0, 1.0)
axs.text(410, 20, "DROK 0-60 V 8 A\n(215 x 115 x 50)", fontsize=8, color="#343a40", ha="center", zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.set_aspect("equal"); axs.set_xlim(-70, 500); axs.set_ylim(-12, 235)
axs.set_xlabel("Y (mm), front -> rear", fontsize=11); axs.set_ylabel("Z (mm)", fontsize=11)
axs.set_title("Y-Z side profile at the wire plane X = 150 mm (section), other parts ghosted", fontsize=13, loc="left")
axs.grid(True, lw=0.3, color="#ddd"); axs.set_axisbelow(True)
def dim_h(ax, x0, x1, y, txt, dy=4, fs=9, color="#0b7285"):
    ax.annotate("", xy=(x0, y), xytext=(x1, y), arrowprops=dict(arrowstyle="<->", color=color, lw=1.0), zorder=9)
    ax.text((x0 + x1) / 2, y + dy, txt, ha="center", va="bottom", fontsize=fs, color=color, zorder=9, bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.5))
def dim_v(ax, x, y0, y1, txt, dx=3, fs=9, color="#0b7285", ha="left"):
    ax.annotate("", xy=(x, y0), xytext=(x, y1), arrowprops=dict(arrowstyle="<->", color=color, lw=1.0), zorder=9)
    ax.text(x + dx, (y0 + y1) / 2, txt, ha=ha, va="center", fontsize=fs, color=color, zorder=9, bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.5))
yt = YT_NOM
dim_h(axs, yt + PART_EDGE, yt + PART_EDGE + D_CUT, 128, "Y cut depth %.1f mm (part front edge to rear edge)" % D_CUT, 3)
axs.annotate("", xy=(-14, 41), xytext=(-14, 95), arrowprops=dict(arrowstyle="<->", color="#0b7285", lw=1.0), zorder=9); axs.text(-17, 68, "Z cut 54 mm (ledge 41 to nozzle tip 95)", rotation=90, ha="right", va="center", fontsize=9, color="#0b7285", zorder=9)
dim_h(axs, YW, Y_RET, -8, "wire Y %.1f to stem return wire %.1f" % (YW, Y_RET), -9)
axs.text(YW + 6, 70, "cutting wire\nY=%.1f" % YW, fontsize=8, color="#e67700", zorder=9, bbox=dict(fc="white", ec="none", alpha=0.8, pad=0.5))
axs.text(-62, 176, "wire C-frame (moves in X)", fontsize=9, color="#7c2d12", zorder=9, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1)); axs.text(70, 52, "U-table (moves in Y)", fontsize=9, color="#b45309", zorder=9, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.text(SPOOL["y"], SPOOL["z"] + 30, "stationary supply spool\n(X 273..305, behind the beam)", fontsize=8, color="#c2410c", ha="center", zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("F3 623 pulley above guide\nwire drops plumb at Y %.0f" % YW, xy=(F3_Y, F3_Z), xytext=(-62, 212), fontsize=8, color="#7c2d12", arrowprops=dict(arrowstyle="->", color="#7c2d12"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("F2 on saddle\n(wire in Z=180 plane)", xy=(F2_Y, Z_RUN), xytext=(235, 205), fontsize=8, color="#7c2d12", arrowprops=dict(arrowstyle="->", color="#7c2d12"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("r3_17 shelf + web\n(on beam front T-slot)", xy=(380, 158), xytext=(350, 112), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("rear gusset + enclosure", xy=(345, 100), xytext=(300, 40), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
pass
# ---------- TOP (X-Y) ----------
zord = sorted([n for n in names if S[n].kind != "wire"], key=lambda n: (S[n].kind != "tank" and 1 or 0, S[n].bb[1][2]))
for n in zord:
    g = proj(meshes[n], (0, 1)); k = S[n].kind
    if k == "tank": draw_geom(axp, g, "#d0ebff", "#74c0fc", 0.5, 0.5, 0.5); continue
    if k == "bar": draw_geom(axp, g, "#ced4da", "#868e96", 1.0, 0.4, 1 + S[n].bb[1][2] / 400)
    elif k == "blank": draw_geom(axp, g, "#adb5bd", "#343a40", 0.85, 0.5, 2 + S[n].bb[1][2] / 400)
    else: draw_geom(axp, g, S[n].color, "#222", 0.92, 0.3, 1 + S[n].bb[1][2] / 400)
cutw = (XW_MIN, XW_MAX)
axp.add_patch(Rectangle((XW_MIN, yt + PART_EDGE), XW_MAX - XW_MIN, D_CUT, fc="none", ec="#d6336c", lw=1.6, ls="--", zorder=20))
axp.text(XW_MIN + 3, yt + PART_EDGE + D_CUT - 3, "usable cut window %.0f x %.1f mm\n(wire X travel x part depth)" % (XW_MAX - XW_MIN, D_CUT), color="#d6336c", fontsize=10, va="top", zorder=21, bbox=dict(fc="white", ec="none", alpha=0.7, pad=1))
dim_h(axp, XW_MIN, XW_MAX, 78, "wire X travel %.0f mm (X = %.0f to %.0f)" % (XW_MAX - XW_MIN, XW_MIN, XW_MAX), -12)
axp.add_patch(Rectangle((55.55, 253.2), 12.82, 14.6, fc="#b197fc", ec="#7048e8", lw=1.4, zorder=22))
axp.annotate("hose clip (CCW tank)\nX 55.6-68.4, Y 253-268, Z 88-100\n5.6 mm outside wire X range\nclear of stem 11.3,\nleft riser 16.7 mm\noverlaps blank footprint only above Z 88", xy=(56, 262), xytext=(-66, 200), fontsize=7, color="#7048e8", arrowprops=dict(arrowstyle="->", color="#7048e8"), zorder=23, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("Y-travel of table %.1f mm\n(Yt %.1f to %.1f)" % (YT_MAX - YT_MIN, YT_MIN, YT_MAX), xy=(58, 120), xytext=(-57, 100), fontsize=8, color="#b45309", arrowprops=dict(arrowstyle="->", color="#b45309"), zorder=22)
cab_line(axp, 0, 1, XC, YT_NOM, 2.2, 1.0)
for xw_, ls_, lw_ in [(XC, "-", 1.8), (XW_MIN, "--", 1.0), (XW_MAX, "--", 1.0)]:
    st_, sp_, ca_ = sc.wire_polys(xw_)
    for pl_ in (st_, sp_, ca_):
        q_ = np.array(pl_); axp.plot(q_[:, 0], q_[:, 1], color="#f08c00", lw=lw_, ls=ls_, zorder=29)
axp.annotate("supply wire: spool -> F1 -> run\nalong Y %.0f -> F2 (on C-frame)" % Y_RUN, xy=(200, Y_RUN), xytext=(322, 372), fontsize=7.5, color="#c2410c", arrowprops=dict(arrowstyle="->", color="#c2410c"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("stationary spool\nX 273..305, Y 404..452", xy=(289, 428), xytext=(330, 455), fontsize=8, color="#c2410c", arrowprops=dict(arrowstyle="->", color="#c2410c"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("2020 column (cut 108.0)\n+ front T plates + rear gusset", xy=(72, 330), xytext=(-68, 300), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("2020 column (cut 108.0)", xy=(228, 330), xytext=(300, 330), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
for xw_, yt_ in [(XW_MIN, YT_MIN), (XW_MIN, YT_MAX), (XW_MAX, YT_MIN), (XW_MAX, YT_MAX)]:
    cab_line(axp, 0, 1, xw_, yt_, 1.0, 0.5, "--", only=("spark_red", "spark_black"))
from matplotlib.lines import Line2D
axp.legend(handles=[Line2D([0], [0], color=CC[k], lw=2, label=l) for k, l in (("psu_pair", "DROK + / - pair to Power Board"), ("gate_gnd", "Gate + GND pair, Logic to Power"), ("sense_pair", "Sense pair, spark tap to Logic"), ("spark_trunk", "spark pair, then red / black bows"), ("res_pair", "10 ohm resistor pair"), ("v12_logic", "12 V runs (Logic, shield, pump, worm)"), ("mot_x", "X stepper cable"), ("mot_y", "Y stepper cable"))] + [Line2D([0], [0], color="#888", lw=1, ls="--", label="bow at X / Y travel extremes")], loc="lower right", fontsize=7.5, framealpha=0.92)
axp.text(160, 432, "DROK PSU 0-60 V 8 A, 215 x 115 x 50\nX 52-267, Y 352-467, on the bench", fontsize=8, color="#212529", ha="center", zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("Uno + CNC Shield V3 + 2x A4988\non r3_15 tray, X -45..41, Y 357..427", xy=(-3, 427), xytext=(-68, 470), fontsize=8, color="#0b7285", arrowprops=dict(arrowstyle="->", color="#0b7285"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.text(358, 215, "red (+): bow\nfollows table Y", fontsize=8, color="#e03131", zorder=31)
axp.text(358, 262, "black (-): bow\nfollows wire X", fontsize=8, color="#343a40", zorder=31)
axp.set_aspect("equal"); axp.set_xlim(-70, 440); axp.set_ylim(-70, 500)
axp.set_xlabel("X (mm), left -> right", fontsize=11); axp.set_ylabel("Y (mm), front -> rear", fontsize=11)
axp.set_title("X-Y top plan at nominal pose (wire X=150, table Y=98.75, CCW tank)", fontsize=13, loc="left")
axp.grid(True, lw=0.3, color="#ddd"); axp.set_axisbelow(True)
fig.suptitle("Desktop Wire EDM Rev 3.2   |   moving-wire C-frame (X) + stationary U-table (Y)   |   cut envelope %.0f x %.1f x 54 mm   |   2020 columns, rear gussets, stationary wire spool   |   0.000 mm3 overlaps, 0.000 deg plumb" % (XW_MAX - XW_MIN, D_CUT), fontsize=12, x=0.5, y=0.985)
fig.savefig("project files", dpi=190, facecolor="white")
print("saved")
