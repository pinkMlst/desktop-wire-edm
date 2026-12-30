import sys
sys.path.insert(0, "project files")
from ld119_label_cutouts import *

RIM = E.RIM
YO = E.Y_LID
S = Sheet(4400, 5100)
S.title(2200, 70, "r3_17b Unified 3-Board Enclosure LID: cutouts labeled for annotation", 46)
S.title(2200, 135, "Overall 180.0 mm (X) x 86.0 mm (Z), plate 2.8 thick (Y 381.4 to 384.2); busbar bosses and divider reach in to Y 370.9   |   the lid outer face is the print bed face", 24, "normal", color="#333")

pw = [E.PB[0] + 6.0 + i * 7.6 for i in range(6)]
uw = [E.UB[0] + 12.0 + i * 12.0 for i in range(3)]

# ---------- OUTER ----------
img, pxc = crop_render(L, "#f6c89a", Cam((0, 1, 0), up=(0, 0, 1)), 2400, 1300)
Po, bo = S.place(img, pxc, 1000, 560, 1.0)
x, y, w, h = bo
S.ax.text(x + w / 2, y + h + 50, "OUTER FACE, viewed from outside (+Y, from behind the machine).  +Z up; +X is on the LEFT in this view", fontsize=25, fontweight="bold", ha="center", va="center", color="#1c3d5a")

# power vents: image right-of-centre? power bay is middle. label above
p_top = Po((pw[3], YO, 126.0))
S.callout(p_top, (p_top[0] + 40, y - 200), "Power bay vents: 6 vertical slots\n2.8 wide (X) x 42.0 long (Z), Z 84.0 to 126.0\ncentres X 128.0 to 166.0, pitch 7.6", size=19)
u_top = Po((uw[1], YO, 116.0))
S.callout(u_top, (x + 330, y - 200), "Uno bay vents (A4988 heatsinks): 3 vertical slots\n2.8 wide (X) x %.1f long (Z), Z %.1f to %.1f\ncentres X %.1f / %.1f / %.1f, pitch 6.0\nre-centred over the flipped heatsinks" % (E.UNO_VENT_Z[1]-E.UNO_VENT_Z[0], E.UNO_VENT_Z[0], E.UNO_VENT_Z[1], E.UNO_VENT_X[0], E.UNO_VENT_X[1], E.UNO_VENT_X[2]), size=19)

# screw holes
sc = E.LID_SCREWS
s_left = Po((sc[3][0], YO, sc[3][1]))  # X 234.2 appears image left
S.callout(s_left, (x - 300, y + 80), "Lid screw holes (x4), dia 3.4 through\nfor M3 into base bosses\nX 90 / 147 / 180.6 / 234.2, all at Z 141.4", size=19)
# busbar counterbores: X 90, image right
cb1 = Po((E.BUS_X, YO, E.BUS_Z_12V))
cb2 = Po((E.BUS_X, YO, E.BUS_Z_GND))
S.callout(cb1, (x + w + 310, cb1[1] - 60), "+12V busbar stud hole\ncounterbore dia 6.2 x 4.2 deep\n(M3 socket-cap head, recessed 1.2)\nthrough bore dia 3.3\ncentre X 90.0, Z 124.0", size=19)
S.callout(cb2, (x + w + 310, cb2[1] + 80), "GND busbar stud hole\ncounterbore dia 6.2 x 4.2 deep\n(M3 socket-cap head, recessed 1.2)\nthrough bore dia 3.3\ncentre X 90.0, Z 83.0", size=19)
S.note(x + w / 2, y + h + 105, "The 4 outer edges of the lid are plain: no notches or cutouts in any side edge. All lid openings go through the flat face.", 21, ha="center", color="#333", weight="bold")

row2 = y + h + 200

# ---------- INNER ----------
imgi, pxi = crop_render(L, "#f6c89a", Cam((0, -1, 0), up=(0, 0, 1)), 1900, 1050)
Pi, bi = S.place(imgi, pxi, 560, row2 + 120, 1.0)
xi, yi, wi, hi = bi
S.ax.text(xi + wi / 2, yi - 50, "INNER FACE, viewed from inside (-Y).  +X right, +Z up", fontsize=24, fontweight="bold", ha="center", va="center", color="#1c3d5a")
bb1 = Pi((E.BUS_X, E.BUS_BOSS_FACE, E.BUS_Z_12V))
S.callout(bb1, (xi - 290, bb1[1] + 40), "Busbar bosses (x2), inner face\ndia 12.0, boss face Y 377.0\nthrough bore dia 3.3\nX 90.0, Z 124.0 (+12V)\nand Z 83.0 (GND)", size=18)
dv = Pi((80.0, E.BUS_DIV_TIP, E.BUS_DIV_Z))
S.callout(dv, (xi + 330, yi + hi + 170), "Insulating divider between studs\n2.4 thick (Z), X 65.6 to 116.9\nstands 10.5 in from lid inner face\ncentre Z 103.5", size=18)
lp = Pi((150.0, RIM - 1.0, 64.0))
S.callout(lp, (xi + wi - 330, yi + hi + 170), "Locating lip (inner face)\n2.0 deep, 2.0 thick\n1.2 clearance to walls\nrelieved at port notches and lid bosses;\ncontinuous over the lowered dividers", size=18)

# ---------- ISO inner ----------
imgk, pxk = crop_render(L, "#f6c89a", Cam((-0.6, -0.9, 0.55), up=(0, 0, 1)), 1700, 1200)
Pk, bk = S.place(imgk, pxk, 2650, row2 + 60, 1.0)
xk, yk, wk, hk = bk
S.ax.text(xk + wk / 2, yi - 50, "ISOMETRIC, inner side: busbar bosses, divider, locating lip", fontsize=24, fontweight="bold", ha="center", va="center", color="#1c3d5a")

S.callout(Pi((150.0, 376.0, 145.2)), (xi + wi / 2 - 120, yi + hi + 470), "Pinch tabs (strain relief), rounded tips R 0.8\nxstep X 67.05..72.95, tip Y 375.8, gap 3.4\nxhar X 144.55..155.45, tip Y 375.2, gap 2.8\nystep Z 83.05..88.95, tip Y 375.8, gap 3.4\npwr left X 108.0..117.0, tip Y 371.4, gap 2.0\npwr right X 120.2..129.2, tip Y 372.1, gap 2.7\n0.3 side clearance inside each base notch", size=17)
S.save(OUT + "r3_17b_cutouts_labeled.png")
print("outer", bo, "inner", bi, "iso", bk, "row2", row2)
