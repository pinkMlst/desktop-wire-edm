import sys
sys.path.insert(0, "project files")
from render_wirefeed_lib import *

W, H, DPI = 2400, 1500, 100
fig = plt.figure(figsize=(W/DPI, H/DPI), dpi=DPI, facecolor="white")
def axpx(x, y, w, h):
    a = fig.add_axes([x/W, y/H, w/W, h/H]); a.set_aspect("equal"); a.axis("off"); return a
def ftxt(x, y, s, **kw): fig.text(x/W, y/H, s, **kw)
def frame(a, c="#999"):
    a.add_patch(Rectangle((a.get_xlim()[0], a.get_ylim()[0]), a.get_xlim()[1]-a.get_xlim()[0], a.get_ylim()[1]-a.get_ylim()[0], fc="none", ec=c, lw=1.5, zorder=100, clip_on=False))
def mark(a, xy, n, tgt=None, r=4.6, fs=12.5, c="#c92a2a"):
    if tgt is not None: a.plot([xy[0], tgt[0]], [xy[1], tgt[1]], color=c, lw=1.1, zorder=60)
    a.add_patch(Circle(xy, r, fc="white", ec=c, lw=1.6, zorder=61))
    a.text(xy[0], xy[1], str(n), fontsize=fs, ha="center", va="center", color=c, fontweight="bold", zorder=62)

ftxt(30, 1470, "Desktop Wire EDM Rev 2: complete wire-feed assembly, true side profile (Y-Z plane through the wire, X = 165.0 mm)", fontsize=21, fontweight="bold", va="center")
ftxt(30, 1440, "Blank shown at c_y = 130 (full Y travel): 80 (X) x 57.5 (Y) x 20 mm.   Wire colors: green = supply, magenta = cutting (0.000 deg plumb), blue = spent return.   All dimensions in mm.", fontsize=14, va="center", color="#444")

# ====================== MAIN VIEW ======================
ax = axpx(20, 30, 1330, 1385)
ax.set_xlim(40, 352); ax.set_ylim(-16, 322.6)
draw_machine(ax); draw_parts(ax); draw_wires(ax)
ax.plot([40, 352], [-5, -5], color="#868e96", lw=2, zorder=1)
ax.plot([217, 217], [17, 132], color="#e03131", lw=1.6, ls=(0, (5, 4)), zorder=29)

# zoom frames on main view
for (y0, y1, z0, z1, tag) in ((173, 243, 91, 158.2, "A"), (186, 252, -5, 58.3, "B")):
    ax.add_patch(Rectangle((y0, z0), y1-y0, z1-z0, fc="none", ec="#e8590c", lw=2.2, ls="--", zorder=70))
ax.text(171, 158, "ZOOM A1", fontsize=15, color="#e8590c", fontweight="bold", ha="right", va="bottom", zorder=71, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
ax.text(184, 4, "ZOOM B1 / B2", fontsize=15, color="#e8590c", fontweight="bold", ha="right", va="center", zorder=71, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
ax.text(170, 267, "ZOOM A2 (front\nview of yoke) ->", fontsize=11.5, color="#e8590c", ha="right", va="center", zorder=71, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))

# dimensions
dim(ax, (195, 52), (241.2, 52), "Y throat 46.2", off=(0, 8), fs=14.5)
ax.text(218, 41.5, "old wrap: 22", fontsize=12.5, color="#c92a2a", ha="center", va="center", zorder=41, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))
dim(ax, (183, 6.5), (183, 64), "57.5\nclear\nunder\nblank", off=(-12, 0), fs=12)
dim(ax, (262, 64), (262, 95), "", fs=12)
for y0, ya in ((64, 239.5), (95, 205)): ax.plot([ya, 262], [y0, y0], color="#0b5394", lw=0.9, ls=":", zorder=39)
lab(ax, (262, 80), (287, 88), "Z cut height 31\n(26 submerged,\nwaterline Z = 90)", fs=12.5, color="#0b5394", ec="#0b5394")
dim(ax, (46, 0.575), (46, 100.4), "99.8", fs=13, rot=90)
ax.text(52.5, 118, "tank inner\nheight", fontsize=12, color="#0b5394", ha="left", va="center")
dim(ax, (54.4, -11), (249.6, -11), "tank inner depth 195.2", fs=13)

# legend block (left gutter)
leg = ["1  upper 2020 wire arm", "2  08b spool yoke (2x M3 T-nut)", "3  28 AWG spool, M8x65 axle, felt drag",
       "4  supply wire, plumb into guide nozzle", "5  08 nozzle holder + upper guide MK8", "6  power MK8 + M6 nut stack (Zoom A)",
       "7  cutting wire, 0.000 deg plumb", "8  07 dipper arm on X beam (existing)", "9  steel blank on 07 shelf",
       "10  acrylic tank + rim, DI water Z = 90", "11  lower 90-deg under-pass (Zoom B)", "12  09 hook over rim, 0 tank holes (Zoom B)",
       "13  spent wire up the rear wall", "14  take-up spool + 12 V worm motor (10)", "15  wire column 2020"]
ax.add_patch(Rectangle((42.5, 322.6-2-len(leg)*6.9-3), 100, len(leg)*6.9+4, fc="white", ec="#999", lw=1.0, zorder=45))
for i, s in enumerate(leg):
    ax.text(45, 322.6 - 6.2 - i*6.9, s, fontsize=11.5, color="#222", ha="left", va="center", zorder=46)

mark(ax, (168, 310), 1); mark(ax, (225, 284), 2); mark(ax, (199, 248), 3)
mark(ax, (178, 208), 4, tgt=(195, 208)); mark(ax, (181, 236), 5); mark(ax, (226, 112), 6, tgt=(204, 103))
mark(ax, (208, 126), 7, tgt=(195, 126)); mark(ax, (167, 118), 8); mark(ax, (215, 74), 9); mark(ax, (85, 60), 10)
mark(ax, (172, 14), 11, tgt=(190, 14)); mark(ax, (270, 100), 12.5) if False else None; mark(ax, (262, 113), 12); mark(ax, (230, 172), 13, tgt=(241.2, 172))
mark(ax, (276, 240), 14); mark(ax, (290, 150), 15)

# ====================== ZOOM PANELS ======================
PW, PH = 500, 480
def panel(x, y, xlim, ylim, title):
    a = axpx(x, y, PW, PH); a.set_xlim(*xlim); a.set_ylim(*ylim)
    ftxt(x, y + PH + 16, title, fontsize=13.5, fontweight="bold", va="center", color="#1a1a1a")
    return a
def box_frame(a, c="#e8590c"):
    x0, x1 = a.get_xlim(); y0, y1 = a.get_ylim()
    a.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc="none", ec=c, lw=2.2, zorder=100, clip_on=False))
def sectfill(a, name, fc, ec, z=9.6, lw=1.3, x0=XC):
    draw(a, sect(S[name].tm, x0), fc, ec=ec, lw=lw, z=z)
def legend(x, ytop, lines, fs=11.2, dy=23):
    for i, s in enumerate(lines):
        ftxt(x, ytop - i*dy, s, fontsize=fs, va="center", color="#222")
def mk(a, xy, n, tgt, r, c="#c92a2a", fs=11.5):
    mark(a, xy, n, tgt=tgt, r=r, fs=fs, c=c)
FS = 11
XA, XB = 1385, 1895
YA, YB = 900, 220            # panel bottoms (px from bottom)

# ---------- A1: power feed (side, section at X=165) ----------
A1 = panel(XA, YA, (173, 243), (91, 158.2), "ZOOM A1: power feed + guide nozzle (08)")
draw_machine(A1); draw_parts(A1); sectfill(A1, "p08", "#ffa94d", "#7f4f00"); draw_wires(A1, lw=2.6)
for n in ("nozzle_power", "nozzle_guide"): draw(A1, G[n], BRASS, ec="#7f6000", lw=1.0, z=12)
for n, fc in (("ring_terminal", "#212529"), ("washer_m6", "#adb5bd"), ("nut_m6", "#868e96")): draw(A1, G[n], fc, ec="#000", lw=0.8, z=13.5)
A1.plot([173, 243], [95.0, 95.0], color="#c92a2a", lw=1.0, ls="--", zorder=39)
A1.text(174, 93.2, "tip Z = 95.0", fontsize=FS, color="#c92a2a", ha="left", va="center", zorder=60)
box_frame(A1)
dim(A1, (218, 135.0), (218, 107.9), "27.1", fs=FS, off=(0, 0))
for z_ in (135.0, 107.9): A1.plot([198, 218], [z_, z_], color="#0b5394", lw=0.8, ls=":", zorder=39)
mk(A1, (205, 152), 1, (195.4, 152), 2.2); mk(A1, (206, 141), 2, (198.7, 141), 2.2)
mk(A1, (210, 111.2), 3, (201.2, 106.3), 2.2); mk(A1, (210, 106.6), 4, (201.8, 103.6), 2.2); mk(A1, (210, 102.0), 5, (202.4, 102.3), 2.2)
mk(A1, (206, 96.5), 6, (197.3, 97.0), 2.2); mk(A1, (181, 112), 7, (186.5, 99.3), 2.2)
legend(XA + 8, YA - 14, ["1  28 AWG supply wire, from spool, plumb into nozzle", "2  upper guide MK8 (spare nozzle, tip down), tip Z = 135.0",
       "3  M6 thin nut 3.2   4  M6 washer 1.6   5  ring terminal 0.8", "6  power MK8 0.4 mm, tip Z = 95.0, hex 7 AF seated in pocket",
       "7  08 boss: hex pocket + 6.8 cone hole, top Z = 101.5", "27.1 = plumb run between the two nozzles (mm)",
       "Stack 0.8 + 1.6 + 3.2 = 5.6 of 6.0 mm thread above hex.", "Terminal sits metal-to-metal on brass hex face; lead exits +X."], fs=10.6, dy=19.5)

# ---------- A2: front view of yoke (X-Z) ----------
A2 = panel(XB, YA, (118, 218), (216, 312), "ZOOM A2: spool yoke 08b, front view")
sx = lambda n: sil(S[n].tm, ax=(0, 2))
A2.add_patch(Rectangle((XC-10, 300), 20, 20, fc=STEEL, ec="#495057", lw=1.0, hatch="//", zorder=3))
draw(A2, sx("p08b"), ABS, ec="#a65e00", lw=1.2, z=9)
draw(A2, sx("spool_supply"), "#ffe066", ec="#a67c00", lw=1.0, z=10)
SPZ = wf.SP_Z; sw = wf.SP_W / 2
for sgn in (-1, 1):
    xa = XC + sgn * sw
    A2.add_patch(Rectangle((min(xa, xa + sgn*2.0), SPZ-10), 2.0, 20, fc="#c9a66b", ec="#5c4a1d", lw=0.9, zorder=11))
    xb = xa + sgn * 2.0
    A2.add_patch(Rectangle((min(xb, xb + sgn*1.6), SPZ-8), 1.6, 16, fc="#adb5bd", ec="#212529", lw=0.9, zorder=11))
for n in ("bolt_spool", "bolthead_spool", "nut_adjust", "nut_lock"): draw(A2, sx(n), "#868e96" if n != "nut_adjust" else "#fcc419", ec="#212529", lw=1.0, z=12)
box_frame(A2)
dim(A2, (XC+wf.YOKE_X0, 244.0), (XC+wf.YOKE_X1, 244.0), "46.0", fs=FS)
mk(A2, (XC, 308), 1, (XC, 304), 2.6); mk(A2, (XC-22, 306), 2, (XC-15, 297), 2.6)
mk(A2, (129, 270), 3, (XC+wf.YOKE_X0-2.5, 270), 2.6); mk(A2, (207, 284), 4, (XC+wf.YOKE_X1+2.5, 280), 2.6)
mk(A2, (XC, 291), 5, None, 2.6); mk(A2, (146.5, 232), 6, (146.5, 252), 2.6)
mk(A2, (188, 232), 7, (188, 255), 2.6); mk(A2, (209, 248), 8, (201.5, 257), 2.6); mk(A2, (172, 252), 9, (XC+3, 260), 2.6)
L = ["1  2020 upper arm (section)", "2  08b plate, 2x M3 to T-slot", "3  cheek A (-X), bolt head side", "4  cheek B (+X)", "5  spool 32 wide x 48 flange", "    (assumed: caliper yours)"]
R = ["6  felt 2 + washer 1.6 each side", "7  drag adjuster nut (in = more)", "8  lock nut     9  M8x65 axle bolt", "46.0 = gap between cheeks"]
for i, s in enumerate(L): ftxt(XB + 8, YA - 14 - i*19.5, s, fontsize=10.6, va="center")
for i, s in enumerate(R): ftxt(XB + 262, YA - 14 - i*19.5, s, fontsize=10.6, va="center")

# ---------- B1: 90-deg under-pass ----------
B1 = panel(XA, YB, (186, 252), (-5, 58.3), "ZOOM B1: 90-degree under-pass (09, 09b)")
draw_machine(B1); draw_parts(B1); draw_wires(B1, lw=2.6)
draw(B1, sect(S["p09"].tm, XC), "#f08c00", ec="#7f4f00", lw=1.3, z=9.6)
for n in ("p09b", "p09d_A"): draw(B1, G[n], ABS2, ec="#7f2704", lw=1.0, z=11)
draw(B1, G["brg_front"], "#f8f9fa", ec="#343a40", lw=1.4, z=11.5)
box_frame(B1)
dim(B1, (248.0, 1.5), (248.0, 27.5), "26", fs=FS, rot=90)
B1.text(198.3, 9.0, "90", fontsize=FS, color=W_CUT, fontweight="bold", ha="center", va="center", zorder=60, bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none"))
B1.text(239.8, 7.0, "90", fontsize=FS, color=W_RET, fontweight="bold", ha="center", va="center", zorder=60, bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none"))
mk(B1, (205, 42), 1, (205.5, 28.4), 2.1); mk(B1, (200, 49), 2, (198.5, 28.5), 2.1); mk(B1, (222, 36), 3, (222.5, 24.5), 2.1)
mk(B1, (231.2, 44), 4, (231.2, 27.7), 2.1); mk(B1, (219, -2.6), 5, (219, 6.4), 2.1); mk(B1, (237.5, 44), 6, (241.2, 35), 2.1); mk(B1, (249.4, 40), 7, (244.8, 34), 2.1)
legend(XA + 8, YB - 14, ["1  front 608-2RS ceramic, centre Y 206.0 Z 17.5; wire lands on", "    front tangent Y = 195.0 (0.000 deg plumb from the MK8)",
       "2  09d flange (26 OD) keeps the wire on the bearing", "3  09 J-arm plate, 26 tall (Z 1.5-27.5), 0.9 above tank floor",
       "4  09b ABS pulley, centre Y 231.2 Z 16.5, wire in 45-deg groove", "5  return wire Z = 6.5 under blank and dipper (clear 57.5)",
       "6  spent wire up at Y = 241.2, 1.8 mm in front of the stem", "7  stem Y 243.0-246.2; both M8x25 axles run along X"], fs=10.6, dy=19.5)

# ---------- B2: hook over rim ----------
B2 = panel(XB, YB, (228, 288), (78, 135.6), "ZOOM B2: 09 hook over the rear rim")
draw_machine(B2); draw_parts(B2); draw_wires(B2, lw=2.6)
draw(B2, sect(S["p09"].tm, XC), "#f08c00", ec="#7f4f00", lw=1.3, z=9.6)
box_frame(B2)
dim(B2, (258, 102.8), (258, 106.0), "", fs=FS)
mk(B2, (233, 128), 1, (239.5, 117), 1.9); mk(B2, (265, 96), 2, (258.3, 104.4), 1.9); mk(B2, (233, 90), 3, (246.3, 92), 1.9)
mk(B2, (264, 84), 4, (251.0, 84), 1.9); mk(B2, (283, 86), 5, (278, 92), 1.9); mk(B2, (263, 91), 6, (254, 95), 1.9)
legend(XB + 8, YB - 14, ["1  fairlead: slot open to the front, thread wire from the side", "2  arch 3.2 mm above rim top (Z 102.8)",
       "3  stem 0.3 mm off the print coordinator's rim lip (lip face Y 246.5)", "4  acrylic wall, inner face Y 248.9 (2.7 behind stem)",
       "5  column flange, 2x M3 into T-slot (Z 78, 98)", "6  the print coordinator's top rim (purple), untouched; no holes in the tank"], fs=10.6, dy=19.5)

fig.savefig('project files', dpi=DPI, facecolor='white')
