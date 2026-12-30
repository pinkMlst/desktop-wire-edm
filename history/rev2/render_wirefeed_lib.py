"""Annotated side-profile (Y-Z) renders for the Rev 2 wire-feed assembly. Code-drawn only."""
import sys, math
sys.path.insert(0, "project files")
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Circle, Rectangle, FancyArrowPatch
from shapely.geometry import Polygon, MultiPolygon, box as sbox
from shapely.ops import unary_union
from scene_wirefeed import build, C_Y_NOM
import build_wirefeed as wf

C_Y = C_Y_NOM
BW, BD, BT = 80.0, 80.0, 50.0
S, p = build(c_y=C_Y, blank=(BW, BD, BT))
XC = wf.XC

def sil(tm, ax=(1, 2)):
    tri = tm.triangles[:, :, list(ax)]
    polys = []
    for t in tri:
        pg = Polygon(t)
        if pg.area > 1e-6: polys.append(pg.buffer(0.01))
    return unary_union(polys)

def sect(tm, x0):
    """section at plane X=x0 -> shapely polygons in (Y,Z)"""
    sec = tm.section(plane_origin=[x0, 0, 0], plane_normal=[1, 0, 0])
    if sec is None: return Polygon()
    segs = []
    for e in sec.entities:
        pts = sec.vertices[e.points]
        segs.append(pts)
    from shapely.geometry import LineString
    from shapely.ops import polygonize
    lines = [LineString([(a[1], a[2]) for a in pts]) for pts in segs]
    return unary_union(list(polygonize(unary_union(lines))))

def draw(ax, geom, fc, ec="#333", lw=0.9, z=2, alpha=1.0, hatch=None):
    gs = geom.geoms if hasattr(geom, "geoms") else [geom]
    for g in gs:
        if g.is_empty or g.geom_type != "Polygon": continue
        ax.add_patch(MPoly(np.array(g.exterior.coords), closed=True, fc=fc, ec=ec, lw=lw, zorder=z, alpha=alpha, hatch=hatch))
        for h in g.interiors:
            ax.add_patch(MPoly(np.array(h.coords), closed=True, fc="white", ec=ec, lw=lw, zorder=z+0.01))

def dim(ax, p0, p1, txt, off=(0, 0), fs=14, color="#0b5394", ha="center", va="center", z=40, bg="white", rot=0):
    ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="<|-|>", color=color, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=14), zorder=z)
    mx, my = (p0[0]+p1[0])/2 + off[0], (p0[1]+p1[1])/2 + off[1]
    ax.text(mx, my, txt, fontsize=fs, color=color, ha=ha, va=va, zorder=z+1, fontweight="bold", rotation=rot,
            bbox=dict(boxstyle="round,pad=0.25", fc=bg, ec=color, lw=1.0))

def lab(ax, xy, xyt, txt, fs=12.5, color="#222", ec="#666", ha="left", z=50):
    ax.annotate(txt, xy=xy, xytext=xyt, fontsize=fs, color=color, ha=ha, va="center", zorder=z,
                arrowprops=dict(arrowstyle="-", color=ec, lw=1.0, shrinkA=0, shrinkB=0),
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=ec, lw=0.9))

# ---------- geometry ----------
G = {}
for n in ("p07", "p07b", "p07c", "blank", "beam", "railX", "carX", "p05", "p08", "p08b", "p09", "p09b", "p09d_A", "p09d_B", "p10", "motor_take", "spool_take",
          "spool_supply", "brg_front", "bolt_front", "bolthead_front", "nut_front", "bolt_rear", "bolthead_rear", "nut_rear",
          "nozzle_power", "nozzle_guide", "ring_terminal", "washer_m6", "nut_m6", "lead_black", "bolt_spool", "bolthead_spool", "nut_adjust", "nut_lock",
          "p11", "p13", "p12", "p14", "plate01_up_L", "plate01_up_R"):
    if n in S: G[n] = sil(S[n].tm)
tank_sec = sect(S["tank"].tm, XC); rim_sec = sect(S["tank_rim"].tm, XC)
col_sec = sect(S["col"].tm, XC); arm_sec = sect(S["arm_up"].tm, XC); barRr_sec = sect(S["bar_Rr"].tm, XC); barF_sec = sect(S["bar_F"].tm, XC)
cradle_sec = sect(S["tank_cradle"].tm, XC)

Z_WATER = 90.0
YIN0, YIN1 = 54.375, 249.6          # tank inner front/rear at floor
ZFLOOR = wf.TANK_IN_FLOOR_Z

STEEL, ABS, ABS2, BRASS = "#c9d1d9", "#f4a261", "#e76f51", "#e6b800"
W_CUT, W_RET, W_SUP = "#d6336c", "#1c7ed6", "#2b8a3e"

def draw_machine(ax, detail=True):
    # water + tank
    ax.add_patch(Rectangle((YIN0+0.5, ZFLOOR), (YIN1-0.9)-(YIN0+0.5), Z_WATER-ZFLOOR, fc="#d0ebff", ec="none", zorder=1))
    ax.plot([YIN0, YIN1], [Z_WATER, Z_WATER], color="#1971c2", lw=1.6, ls="--", zorder=3)
    draw(ax, tank_sec, "#a5d8ff", ec="#1864ab", lw=1.0, z=4)
    draw(ax, rim_sec, "#b197fc", ec="#5f3dc4", lw=0.8, z=5)
    draw(ax, cradle_sec, "#b197fc", ec="#5f3dc4", lw=0.8, z=4)
    # frame sections at X=xc
    for sec in (col_sec, arm_sec, barRr_sec, barF_sec): draw(ax, sec, STEEL, ec="#495057", lw=1.0, z=3, hatch="//")
    # context: beam stack and boxes
    for n in ("p11", "p13", "p12", "p14"): draw(ax, G[n], "#e9ecef", ec="#adb5bd", lw=0.6, z=2.5)
    for n in ("beam", "railX", "carX", "p05"): draw(ax, G[n], "#dee2e6", ec="#868e96", lw=0.8, z=6)

def draw_parts(ax):
    for n_ in ("p07", "p07b", "p07c"): draw(ax, G[n_], "#ffd8a8", ec="#a65e00", lw=1.0, z=7)
    draw(ax, G["blank"], "#868e96", ec="#343a40", lw=1.4, z=8)
    for n in ("p08", "p08b", "p09", "p10"): draw(ax, G[n], ABS, ec="#a65e00", lw=1.0, z=9)
    draw(ax, G["motor_take"], "#495057", ec="#212529", lw=0.8, z=9.5)
    draw(ax, G["spool_take"], "#74c0fc", ec="#1864ab", lw=1.0, z=10)
    draw(ax, G["spool_supply"], "#ffe066", ec="#a67c00", lw=1.0, z=10)
    for n in ("plate01_up_L",): draw(ax, G[n], "#4c6ef5", ec="#364fc7", lw=0.6, z=8.5, alpha=0.5)
    for n in ("p09b", "p09d_A"): draw(ax, G[n], ABS2, ec="#7f2704", lw=1.0, z=11)
    draw(ax, G["brg_front"], "#f8f9fa", ec="#343a40", lw=1.3, z=11.5)
    for n in ("bolt_front", "bolt_rear", "bolt_spool", "bolthead_front", "bolthead_rear", "bolthead_spool", "nut_front", "nut_rear", "nut_adjust", "nut_lock"):
        draw(ax, G[n], "#868e96", ec="#212529", lw=0.7, z=12)
    for n in ("nozzle_power", "nozzle_guide"): draw(ax, G[n], BRASS, ec="#7f6000", lw=0.9, z=12)
    draw(ax, G["ring_terminal"], "#212529", ec="#000", lw=0.6, z=13); draw(ax, G["washer_m6"], "#adb5bd", ec="#212529", lw=0.7, z=13); draw(ax, G["nut_m6"], "#868e96", ec="#212529", lw=0.8, z=13)
    draw(ax, G["lead_black"], "#212529", ec="#000", lw=0.6, z=13)

def draw_wires(ax, lw=2.2):
    yw = wf.YW
    T1 = p["T1"]; T2 = p["T2"]
    ztop = p["P_top"][1]
    ax.plot([T1[0], yw], [T1[1], ztop], color=W_SUP, lw=lw, zorder=30, solid_capstyle="round")
    ax.plot([yw, yw], [ztop, wf.Z_BRG_F], color=W_CUT, lw=lw, zorder=30)
    th = np.radians(np.linspace(180, 270, 20)); fy = wf.Y_BRG_F + wf.R_WIRE_BRG*np.cos(th); fz = wf.Z_BRG_F + wf.R_WIRE_BRG*np.sin(th)
    th2 = np.radians(np.linspace(270, 360, 20)); ry = wf.Y_PUL_R + wf.R_WIRE_PUL*np.cos(th2); rz = wf.Z_PUL_R + wf.R_WIRE_PUL*np.sin(th2)
    pts = [(a, b) for a, b in zip(fy, fz)] + [(a, b) for a, b in zip(ry, rz)] + [(wf.Y_RET, wf.ARCH_Z1 + 2.0), (T2[0], T2[1])]
    ax.plot([q[0] for q in pts], [q[1] for q in pts], color=W_RET, lw=lw, zorder=30, solid_capstyle="round")
