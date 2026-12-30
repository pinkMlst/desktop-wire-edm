import sys
sys.path.insert(0, "project files")
from render_wirefeed_lib import *
import json
AUD = json.load(open("project files"))
YWIRE = wf.YW; YF = wf.Y_FRONT_LIP; YR = wf.Y_RET
CYMIN, CYMAX = AUD["limits"]["c_y_min"], AUD["limits"]["c_y_max"]
W, H, DPI = 2400, 1500, 100
fig = plt.figure(figsize=(W/DPI, H/DPI), dpi=DPI, facecolor="white")
def axpx(x, y, w, h, anchor="C"):
    a = fig.add_axes([x/W, y/H, w/W, h/H]); a.set_aspect("equal"); a.axis("off"); a.set_anchor(anchor); return a
def ftxt(x, y, s, **kw): fig.text(x/W, y/H, s, **kw)
def mark(a, xy, n, tgt=None, r=4.6, fs=12.5, c="#c92a2a"):
    if tgt is not None: a.plot([xy[0], tgt[0]], [xy[1], tgt[1]], color=c, lw=1.1, zorder=60)
    a.add_patch(Circle(xy, r, fc="white", ec=c, lw=1.6, zorder=61))
    a.text(xy[0], xy[1], str(n), fontsize=fs, ha="center", va="center", color=c, fontweight="bold", zorder=62)
def tag(a, x, y, s, fs=11.5, c="#222", ha="center", ec="none", rot=0, z=55):
    a.text(x, y, s, fontsize=fs, color=c, ha=ha, va="center", zorder=z, rotation=rot, bbox=dict(boxstyle="round,pad=0.15", fc="white", ec=ec, lw=0.8))
def box_frame(a, c="#e8590c"):
    x0, x1 = a.get_xlim(); y0, y1 = a.get_ylim()
    a.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc="none", ec=c, lw=2.2, zorder=100, clip_on=False))

ftxt(30, 1470, "Desktop Wire EDM Rev 2: wire centred in the tank (Y = %.2f), 80 x 80 mm blank, side profile Y-Z at X = 165.0 + plan view" % YWIRE, fontsize=21, fontweight="bold", va="center")
ftxt(30, 1440, "Wire at the exact midpoint of front rim lip (Y 57.5) and spent-wire return (Y 241.2): %.2f mm each side.  Magenta = cutting wire (0.000 deg plumb), green = supply, blue = spent return.  Dashed red = blank at c_y limits.  mm." % (YWIRE-YF), fontsize=14, va="center", color="#444")

# ====================== MAIN VIEW (Y-Z) ======================
ax = axpx(20, 30, 1350, 1385, "N")
ax.set_xlim(40, 352); ax.set_ylim(-40, 322.6)
draw_machine(ax); draw_parts(ax); draw_wires(ax)
ax.plot([40, 352], [-5, -5], color="#868e96", lw=2, zorder=1)
BZ0, BZ1 = wf.BLANK_Z0, wf.BLANK_Z0 + BT
yc = 0.5*(wf.POCK_Y0 + wf.POCK_Y1)
for cy_, lab_, tx in ((CYMIN, "c_y min", 83), (CYMAX, "c_y max", 219)):
    ya, yb = cy_ + yc - BD/2, cy_ + yc + BD/2
    ax.add_patch(Rectangle((ya, BZ0), yb-ya, BZ1-BZ0, fc="none", ec="#c92a2a", lw=1.6, ls=(0, (5, 3)), zorder=35))
    tag(ax, tx, 62, lab_, fs=10.5, c="#c92a2a")
dim(ax, (YF, 44), (CYMIN + yc - BD/2, 44), "9.85", fs=11, off=(0, 7))
dim(ax, (CYMAX + yc + BD/2, 44), (YR, 44), "9.85", fs=11, off=(0, 7))
# Y throat dims below the tank
for yy in (YF, YWIRE, YR): ax.plot([yy, yy], [-34, 20 if yy != YF else 87.0], color="#0b5394", lw=0.9, ls=":", zorder=39)
dim(ax, (YF, -33), (YWIRE, -33), "%.2f in front of wire" % (YWIRE-YF), fs=13.5)
dim(ax, (YWIRE, -33), (YR, -33), "%.2f behind wire" % (YR-YWIRE), fs=13.5)
dim(ax, (wf.Y_FRONT_LIP-3.1, -17), (249.6, -17), "tank inner depth 195.2", fs=12) if False else dim(ax, (54.4, -19), (249.6, -19), "tank inner depth 195.2", fs=12)
# Z dims
dim(ax, (121.0, wf.Z_WIRE_LOW), (121.0, BZ0), "%.1f" % (BZ0-wf.Z_WIRE_LOW), fs=12, rot=90)
dim(ax, (121.0, BZ0), (121.0, BZ1), "50", fs=12, rot=90)
dim(ax, (46, 0.575), (46, 100.4), "99.8", fs=13, rot=90)
tag(ax, 52.5, 118, "tank inner height", fs=11.5, c="#0b5394", ha="left")

PX_L = 1390
leg = ["1  upper 2020 wire arm", "2  08b spool yoke (2x M3 T-nut)", "3  28 AWG spool, felt drag, M8 axle",
       "4  supply wire, plumb into guide nozzle", "5  08 holder, stem BEHIND the wire", "6  power MK8 + M6 nut stack",
       "7  cutting wire Y = 149.35, 0.000 deg", "8  07 / 07b / 07c blank carrier (X side)", "9  80 x 80 x 50 blank (nominal)",
       "10  acrylic tank + rim, DI water Z = 90", "11  90-deg under-pass, long leg + web", "12  09 hook over rim, 0 tank holes",
       "13  spent wire up the rear wall", "14  take-up spool + worm motor (10)", "15  wire column 2020"]
for i, s in enumerate(leg):
    ftxt(PX_L + (i // 5) * 330, 128 - (i % 5) * 20, s, fontsize=10.8, va="center", color="#222")
ftxt(PX_L, 150, "MAIN VIEW KEY", fontsize=11.5, fontweight="bold", va="center")
mark(ax, (190, 310), 1); mark(ax, (96, 296), 2, tgt=(112, 296)); mark(ax, (96, 262), 3, tgt=(107.5, 262))
mark(ax, (128, 226), 4, tgt=(YWIRE, 226)); mark(ax, (192, 250), 5, tgt=(169.3, 250)); mark(ax, (186, 108), 6, tgt=(156, 100))
mark(ax, (128, 128), 7, tgt=(YWIRE, 128)); mark(ax, (200, 135), 8, tgt=(190, 135)); mark(ax, (226, 80), 9, tgt=(189.3, 80))
mark(ax, (68, 20), 10); mark(ax, (134, 5), 11, tgt=(150.0, 6.5)); mark(ax, (262, 113), 12); mark(ax, (232, 172), 13, tgt=(241.2, 172))
mark(ax, (276, 240), 14); mark(ax, (290, 150), 15)
for (y0, y1, z0, z1, nm) in ((97, 205, 25, 100, "C"), (140, 250, -4, 40, "D")):
    ax.add_patch(Rectangle((y0, z0), y1-y0, z1-z0, fc="none", ec="#e8590c", lw=2.0, ls="--", zorder=70))
tag(ax, 96, 100, "ZOOM C", fs=13, c="#e8590c", ha="right"); tag(ax, 138, 28, "ZOOM D", fs=13, c="#e8590c", ha="right")

# ====================== PLAN VIEW (X-Y) ======================
PX0, PY0, PWID, PHT = 1390, 740, 980, 660
ftxt(PX0, PY0 + PHT + 12, "PLAN VIEW (X-Y) at nominal pose, 80 x 80 blank", fontsize=13.5, fontweight="bold", va="center")
pa = axpx(PX0, PY0, PWID, PHT, "N"); pa.set_xlim(30, 300); pa.set_ylim(45, 258)
def rect(a, x0, y0, x1, y1, fc, ec, lw=1.0, z=2, ls="-", alpha=1.0):
    a.add_patch(Rectangle((x0, y0), x1-x0, y1-y0, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls, alpha=alpha))
rect(pa, 38.79, 51.2, 291.21, 252.8, "#a5d8ff", "#1864ab", 1.2, 1)
rect(pa, 42.0, 54.4, 288.0, 249.6, "#d0ebff", "#1864ab", 0.8, 2)
rect(pa, 44.3, YF, 285.7, 246.5, "none", "#5f3dc4", 1.6, 3, ls=(0, (6, 3)))
tag(pa, 262, YF + 3.2, "the print coordinator rim lip: Y 57.5 front, Y 246.5 rear", fs=10.5, c="#5f3dc4")
def sil2(n): return sil(S[n].tm, ax=(0, 1))
draw(pa, sil2("p09"), "#ffe3c2", ec="#a65e00", lw=0.8, z=4, alpha=1.0)
draw(pa, sil2("p07"), "#ffd8a8", ec="#a65e00", lw=0.8, z=5, alpha=0.55)
draw(pa, sil2("p07b"), "#ffc078", ec="#a65e00", lw=1.0, z=6)
draw(pa, sil2("p07c"), "#f4a261", ec="#a65e00", lw=1.0, z=7)
draw(pa, sil2("p08"), "#ffe3c2", ec="#a65e00", lw=0.8, z=5.5, alpha=0.6)
bx0, bx1 = 165 - BW/2, 165 + BW/2; by0, by1 = C_Y + yc - BD/2, C_Y + yc + BD/2
rect(pa, bx0, by0, bx1, by1, "#868e96", "#343a40", 1.6, 8, alpha=0.88)
for cy_, nm in ((CYMIN, "c_y min"), (CYMAX, "c_y max")):
    rect(pa, bx0, cy_ + yc - BD/2, bx1, cy_ + yc + BD/2, "none", "#c92a2a", 1.5, 9, ls=(0, (5, 3)))
tag(pa, 165, by0 - 0.0 + 6, "blank at c_y max shown dashed", fs=1, c="white", z=1) if False else None
pa.plot([48, 285], [YWIRE, YWIRE], color="#0b5394", lw=0.9, ls=(0, (6, 4)), zorder=12)
pa.add_patch(Circle((165, YWIRE), 2.0, fc=W_CUT, ec="white", lw=1.0, zorder=14)); pa.add_patch(Circle((165, YR), 2.0, fc=W_RET, ec="white", lw=1.0, zorder=14))
pa.add_patch(Circle((165, wf.Y_BRG_F), wf.BRG_D/2, fc="none", ec="#343a40", lw=1.0, zorder=13)); pa.add_patch(Circle((165, wf.Y_PUL_R), wf.PUL_D/2, fc="none", ec="#7f2704", lw=1.0, zorder=13))
tag(pa, 219, YWIRE + 5.2, "cutting wire Y = %.2f (X = 165.0)" % YWIRE, fs=11.0, c=W_CUT, ec=W_CUT, z=20, ha="left")
tag(pa, 283, YR - 5.5, "spent wire Y = 241.2", fs=11.0, c=W_RET, ec=W_RET, z=20, ha="right")
dim(pa, (62, YF), (62, YWIRE), "%.2f" % (YWIRE-YF), fs=13.5, rot=90)
dim(pa, (62, YWIRE), (62, YR), "%.2f" % (YR-YWIRE), fs=13.5, rot=90)
dim(pa, (bx0, by0 - 4.5), (bx1, by0 - 4.5), "80", fs=13)
dim(pa, (bx1 + 5.5, by0), (bx1 + 5.5, by1), "80", fs=13, rot=90)
dim(pa, (bx0 - 5.5, by0), (bx0 - 5.5, 189.35 if False else by1), "", fs=13)
tag(pa, 256, 182, "c_y max %.2f:\nblank rear edge %.2f\n9.85 to return wire" % (CYMAX, CYMAX + yc + BD/2), fs=10.5, c="#c92a2a", ec="#c92a2a")
tag(pa, 256, 100, "c_y min %.2f:\nblank front edge %.2f\n9.85 to front lip" % (CYMIN, CYMIN + yc - BD/2), fs=10.5, c="#c92a2a", ec="#c92a2a")
tag(pa, 100, 226, "07b stem plate, on the -X side:\nclear of the 85 x 85 cut zone", fs=10.5, ec="#a65e00")
tag(pa, 150, 62, "07 bracket + link at Z 161 (above)", fs=10.5, ec="#a65e00")
tag(pa, 232, 76, "07c clamp frame:\n2 mm rails, 4 corner pads,\n2 M3 edge clamp screws", fs=10.5, ec="#a65e00")
tag(pa, 190, 222, "08 holder + 09 J-arm\n(above / below the blank)", fs=10.5, ec="#a65e00")

# ====================== ZOOM C: carrier + blank (Y-Z) ======================
ZX1, ZX2, ZY, ZW, ZH = 1390, 1890, 355, 490, 330
ftxt(ZX1, 700, "ZOOM C: blank pocket, section X = 165", fontsize=13, fontweight="bold", va="center")
Zc = axpx(ZX1, ZY, ZW, ZH, "N"); Zc.set_xlim(97, 205); Zc.set_ylim(25, 100)
Zc.add_patch(Rectangle((97, wf.TANK_IN_FLOOR_Z), 108, 90 - wf.TANK_IN_FLOOR_Z, fc="#d0ebff", ec="none", zorder=1)) if False else None
Zc.add_patch(Rectangle((97, 25), 108, 65, fc="#d0ebff", ec="none", zorder=1)); Zc.plot([97, 205], [90, 90], color="#1971c2", lw=1.4, ls="--", zorder=3)
draw(Zc, G["p07c"], "#ffd8a8", ec="#a65e00", lw=1.0, z=7)
draw(Zc, sect(S["p07c"].tm, XC), "#f4a261", ec="#7f4f00", lw=1.2, z=8)
draw(Zc, sect(S["blank"].tm, XC), "#868e96", ec="#343a40", lw=1.5, z=9)
draw(Zc, G["p09d_A"], ABS2, ec="#7f2704", lw=1.0, z=9); draw(Zc, G["brg_front"], "#f8f9fa", ec="#343a40", lw=1.2, z=9.5)
Zc.plot([YWIRE, YWIRE], [25, 100], color=W_CUT, lw=2.4, zorder=30)
draw(Zc, G["p08"], "#ffe3c2", ec="#a65e00", lw=1.0, z=5)
box_frame(Zc)
Yb0, Yb1 = C_Y + yc - BD/2, C_Y + yc + BD/2
dim(Zc, (Yb0, 93), (Yb1, 93), "80 blank", fs=11.5)
dim(Zc, (116.0, wf.FR_Z0), (116.0, wf.PAD_Z1), "", fs=10)
dim(Zc, (200.0, 30.5), (200.0, wf.FR_Z0), "", fs=10)
mk = lambda xy, n, tgt: mark(Zc, xy, n, tgt=tgt, r=2.6, fs=10.5)
mk((113, 78), 1, (C_Y + wf.POCK_Y0 - 1.0, 44)); mk((186, 78), 2, (Yb1 - 5, 62)); mk((128, 31.5), 3, (140, 36.0)); mk((181, 30.0), 4, (170.0, 27.0)); mk((176, 95.5), 5, (YWIRE + 1.0, 95.5))
mk((108, 62), 6, (C_Y + wf.POCK_Y0 + 6, 35.0)) if False else None
ZL = ["1  07c front rail, 2.0 thick (rear rail mirrors it), top Z 47", "2  blank 80 x 80 x 50, bottom Z 37.5, top Z 87.5 (waterline 90)",
      "3  corner pad Z 32.5..37.5, 8 mm clear of an 84 dia circle", "4  09d flange top Z 30.5: 2.0 under the frame bottom Z 32.5",
      "5  power nozzle tip Z 95.0: 7.5 above blank top", "Pocket 85 x 85; edge clamp = 2 M3 set screws, no holes"]
for i, s in enumerate(ZL): ftxt(ZX1 + 6, 337 - i*19, s, fontsize=10.2, va="center", color="#222")

# ====================== ZOOM D: under-pass (Y-Z) ======================
ftxt(ZX2, 700, "ZOOM D: under-pass, long leg + web", fontsize=13, fontweight="bold", va="center")
Zd = axpx(ZX2, ZY, ZW, ZH, "N"); Zd.set_xlim(140, 250); Zd.set_ylim(-4, 41)
Zd.add_patch(Rectangle((140, wf.TANK_IN_FLOOR_Z), 110, 41 - wf.TANK_IN_FLOOR_Z, fc="#d0ebff", ec="none", zorder=1))
draw(Zd, tank_sec, "#a5d8ff", ec="#1864ab", lw=1.0, z=4)
draw(Zd, G["p07c"], "#ffd8a8", ec="#a65e00", lw=1.0, z=6)
draw(Zd, sect(S["p07c"].tm, XC), "#f4a261", ec="#7f4f00", lw=1.0, z=7)
draw(Zd, sect(S["p09"].tm, XC), "#f08c00", ec="#7f4f00", lw=1.3, z=9.6)
draw(Zd, G["p09"], "#ffe3c2", ec="#a65e00", lw=0.8, z=9)
for n in ("p09b", "p09d_A"): draw(Zd, G[n], ABS2, ec="#7f2704", lw=1.0, z=11)
draw(Zd, G["brg_front"], "#f8f9fa", ec="#343a40", lw=1.3, z=11.5)
draw_wires(Zd, lw=2.6)
box_frame(Zd)
dim(Zd, (178, wf.Z_WIRE_LOW), (178, wf.FR_Z0), "26.0", fs=11, rot=90)
dim(Zd, (200, 4.0), (200, 6.5), "", fs=10)
mk2 = lambda xy, n, tgt: mark(Zd, xy, n, tgt=tgt, r=2.2, fs=10.5)
mk2((153, 28), 1, (160.35, 22.0)); mk2((185, 33), 2, (185, 28)) if False else None
mk2((200, 15), 2, (190, 2.8)); mk2((222, 34), 3, (222, 6.6)); mk2((236, 34), 4, (231.2, 27.0)); mk2((246, 22), 5, (244.5, 22.0)); mk2((166, 0.3), 6, (166, 5.0)) if False else None
DL = ["1  front 608-2RS + 09d flange, wire tangent Y 149.35", "2  low web X +-10, Z 1.5..4.0 on the long bottom leg (82 mm)",
      "3  return wire Z = 6.5, 2.5 above the web, 26.0 under carrier", "4  09b pulley: spent wire turns up at Y = 241.2",
      "5  09 stem Y 243.0..246.2 (0.3 off the print coordinator's lip)", "Carrier frame sits Z 32.5: 2.0 above the flange tops"]
for i, s in enumerate(DL): ftxt(ZX2 + 6, 337 - i*19, s, fontsize=10.2, va="center", color="#222")
fig.savefig('project files', dpi=DPI, facecolor='white')
print("ok")
