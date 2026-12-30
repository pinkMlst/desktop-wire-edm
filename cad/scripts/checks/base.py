import sys
sys.path.insert(0, "project files")
from ld119_label_cutouts import *

RIM = E.RIM
S = Sheet(4400, 7400)
S.title(2200, 70, "r3_17a Unified 3-Board Enclosure BASE: cutouts labeled for annotation", 46)
S.title(2200, 135, "Overall 180.0 mm (X) x 41.4 mm (Y) x 86.0 mm (Z)   |   walls 2.8, back plate 3.2   |   every wall opening is a notch open to the rim (lid side, +Y)   |   light blue tint marks each notch opening", 24, "normal", color="#333")


from matplotlib.patches import Polygon
def tint(P, pts, fc="#00b4d8", alpha=0.38):
    q = [P(p) for p in pts]
    S.ax.add_patch(Polygon(q, closed=True, fc=fc, ec="#0077b6", lw=2.0, alpha=alpha, zorder=3))
RIMY = RIM

# ---------------- PLAN ----------------
img, pxc = crop_render(B, "#f0a35e", Cam((0, 1, 0), up=(0, 0, 1)), 2400, 1300)
Pp, bp = S.place(img, pxc, 1000, 440, 1.0)
x, y, w, h = bp
S.ax.text(x + w / 2, y - 80, "PLAN: looking into the open base from the lid side (+Y, from behind the machine).  +Z up; +X is on the LEFT in this view", fontsize=26, fontweight="bold", ha="center", va="center", color="#1c3d5a")
S.ax.text(x + 10, y - 8, "TOP wall (+Z)", fontsize=19, fontweight="bold", ha="right", va="bottom", color="#1c3d5a")
S.ax.text(x + w / 2, y + h + 8, "BOTTOM wall (-Z)", fontsize=19, fontweight="bold", ha="center", va="top", color="#1c3d5a")

def zone(xa, xb, za, zb, col):
    a = Pp((xa, 346, zb)); b = Pp((xb, 346, za))
    S.ax.add_patch(Rectangle((min(a[0], b[0]), min(a[1], b[1])), abs(b[0] - a[0]), abs(b[1] - a[1]), fill=True, fc=col, ec=col, alpha=0.28, lw=2.5, ls="--", zorder=2))
    return Pp(((xa + xb) / 2, 346, (za + zb) / 2))
def zlabel(c, s, col, tc):
    S.ax.text(c[0], c[1] + 150, s, fontsize=21, fontweight="bold", ha="center", va="center", color=tc, zorder=4,
              bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=col, alpha=0.88))
zlabel(zone(E.LB[0], E.LB[1], E.LB_Z[0], E.LB_Z[1], "#2f9e44"), "LOGIC bay (-X)\nperfboard 50 x 70\n(Pico, TC4420)", "#2f9e44", "#1b5e34")
zlabel(zone(E.PB[0], E.PB[1], E.LB_Z[0], E.LB_Z[1], "#e8590c"), "POWER bay (middle)\nperfboard 50 x 70\n(caps, IRFP250N)", "#e8590c", "#a33b00")
zlabel(zone(E.UB[0], E.UB[1], E.UB_Z[0], E.UB_Z[1], "#1971c2"), "UNO bay (+X)\nArduino Uno + CNC Shield\nflipped 180 deg: USB-B end DOWN (-Z)", "#1971c2", "#0b4a8a")

ja = Pp(((E.P_A[0] + E.P_A[1]) / 2, E.PART_TOP, 105.0))
jb = Pp(((E.P_B[0] + E.P_B[1]) / 2, E.PART_TOP, 105.0))
S.callout(jb, (jb[0], y + h + 170), "Divider B lowered (power <-> Uno)\nfull height, top Y %.1f\n12.0 below rim %.1f, no jumper notch" % (E.PART_TOP, RIM), size=18)
S.callout(ja, (ja[0], y + h + 170), "Divider A lowered (logic <-> power)\nfull height, top Y %.1f\n12.0 below rim %.1f, no jumper notch" % (E.PART_TOP, RIM), size=18)

m_hi = Pp((215.0, 341.6, 118.0))
S.callout(m_hi, (x - 300, m_hi[1] - 10), "Column mount slots, right column\n(x2, through back plate)\nhorizontal 9.4 long x 3.4 wide\n(+-3.0 X adjustment), X 215, Z 76 / 118", size=18)
m_hi2 = Pp((85.0, 341.6, 118.0))
S.callout(m_hi2, (x + w + 300, m_hi2[1] - 10), "Column mount slots, left column\n(x2, through back plate)\nhorizontal 9.4 long x 3.4 wide\n(+-3.0 X adjustment), X 85, Z 76 / 118", size=18)

lb_px = Pp((234.2, RIM, 141.4))
S.callout(lb_px, (x - 300, y + 30), "Lid screw bosses (x4)\ndia 6.0, M3 pilot dia 2.6 x 10.0 deep\nX 90 / 147 / 180.6 / 234.2, all at Z 141.4", size=18)
so = Pp((229.8, E.BD_Y0, 83.24))
S.callout(so, (x - 300, y + h - 40), "Board standoffs (x12, 4 per board)\ndia 6.0 x 6.0 tall\nM3 pilot dia 2.75 x 5.5 deep", size=18)

pp = Pp((140.5, 360.0, 140.4))
S.callout(pp, (x + w + 300, y + h - 40), "Zip-tie anchor posts (x8, pairs)\nfrom back plate Y 343.2 to Y 367.0\ndiamond tie slot 3.0 wide, centre Y 363.5\nfor 2.5 mm zip ties, inside xstep, xhar,\nystep and pwr notches", size=18)
plan_bottom = y + h + 170 + 100

# ---------------- BACK PLATE + ISO ----------------
imgb, pxb = crop_render(B, "#f0a35e", Cam((0, -1, 0), up=(0, 0, 1)), 1700, 950)
Pb, bb = S.place(imgb, pxb, 250, plan_bottom + 150, 1.0)
xb, yb, wb, hb = bb
S.ax.text(xb + wb / 2, yb - 40, "BACK PLATE, viewed from the frame side (-Y).  +X right, +Z up", fontsize=24, fontweight="bold", ha="center", va="center", color="#1c3d5a")
s1 = Pb((85.0, 340.0, 76.0))
S.callout(s1, (xb + 200, yb + hb + 130), "Left column mount slots (x2)\nhorizontal rounded slots\n9.4 long x 3.4 wide\ncentres X 85, Z 76 and 118", size=18)
s3 = Pb((215.0, 340.0, 76.0))
S.callout(s3, (xb + wb - 200, yb + hb + 130), "Right column mount slots (x2)\nhorizontal rounded slots\n9.4 long x 3.4 wide\ncentres X 215, Z 76 and 118", size=18)

imgi, pxi = crop_render(B, "#f0a35e", Cam((-0.7, 0.9, 0.6), up=(0, 0, 1)), 1700, 1200)
Pi, bi = S.place(imgi, pxi, 2500, plan_bottom + 110, 1.0)
xi, yi, wi, hi = bi
S.ax.text(xi + wi / 2, yi - 40, "ISOMETRIC from the lid side: top wall, left wall (-X) and cavity", fontsize=24, fontweight="bold", ha="center", va="center", color="#1c3d5a")

row2_bottom = max(yb + hb + 130 + 90, yi + hi)

# ---------------- WALL VIEWS ----------------
wall_top = row2_bottom + 170
# TOP wall
imgt, pxt = crop_render(B, "#f0a35e", Cam((0, 0, 1), up=(0, 1, 0)), 3300, 900)
Pt, bt = S.place(imgt, pxt, 550, wall_top, 1.0)
xt, yt, wt, ht = bt
S.ax.text(xt + wt / 2, yt + ht + 40, "TOP WALL (+Z), viewed from above.  +X right; rim (lid side, +Y) at the TOP edge", fontsize=24, fontweight="bold", ha="center", va="center", color="#1c3d5a")
# notches open at rim: target middle of notch in Y
_xw = E.PORTS["xstep"]["w"]; _hw = E.PORTS["xhar"]["w"]
tint(Pt, [(70-_xw/2, RIM-9, 148), (70+_xw/2, RIM-9, 148), (70+_xw/2, RIM, 148), (70-_xw/2, RIM, 148)])
tint(Pt, [(150-_hw/2, RIM-9, 148), (150+_hw/2, RIM-9, 148), (150+_hw/2, RIM, 148), (150-_hw/2, RIM, 148)])
def top_t(cx, yfloor):
    return Pt((cx, (yfloor + RIM) / 2, 148.0))
t_xs = top_t(70.0, RIM - 9.0)
t_xh = top_t(150.0, RIM - 9.0)
S.callout(t_xs, (xt + 330, yt - 170), "X stepper: 1x 4-core NEMA17 cable\n%.1f wide (X) x 9.0 deep from rim\ncentre X 70.0, floor Z 139.0, floor Y 372.4\nlid pinch tab leaves 3.4 gap" % _xw, size=19)
S.callout(t_xh, (xt + wt * 0.52, yt - 170), "X carriage + spark leads: 4 wires\nworkpiece (+), nozzle (-) 16 AWG + take-up 12 V pair\n%.1f wide (X) x 9.0 deep from rim\ncentre X 150.0, floor Z 139.0, floor Y 372.4\nlid pinch tab leaves 2.8 gap" % _hw, size=19)
S.note(xt + wt - 560, yt - 170, "USB-B notch moved to the BOTTOM wall\n(Uno flipped 180 deg); top wall here is solid", 19, ha="center", color="#0b2545", weight="bold")


# BOTTOM wall
yb0 = yt + ht + 330
imgbo, pxbo = crop_render(B, "#f0a35e", Cam((0, 0, -1), up=(0, -1, 0)), 3300, 900)
Pbo, bbo = S.place(imgbo, pxbo, 550, yb0, 1.0)
xo, yo, wo, ho = bbo
S.ax.text(xo + wo / 2, yo - 40, "BOTTOM WALL (-Z), viewed from below.  +X right; rim (lid side, +Y) at the BOTTOM edge", fontsize=24, fontweight="bold", ha="center", va="center", color="#1c3d5a")
_ux = E.USB_CX
_pw = E.PORTS["pwr"]; _pc = _pw["c"]; _ph = _pw["w"] / 2
for (a, b, yf) in ((_pc - _ph, _pc + _ph, RIM-12), (_ux - 10.0, _ux + 10.0, E.USB_FLOOR_Y)):
    tint(Pbo, [(a, yf, 62), (b, yf, 62), (b, RIM, 62), (a, RIM, 62)])
def bot_t(cx):
    return Pbo((cx, (RIM - 12.0 + RIM) / 2, 62.0))
lab_y = yo + ho + 190
S.callout(bot_t(_pc), (Pbo((_pc, 370, 62))[0] + 40, lab_y + 60), "Power entry (combined):\n12 V + pump left of divider A,\n60 V DROK right of divider A\n%.1f wide (X) x 12.0 deep from rim\ncentre X %.1f (X %.1f to %.1f), top of notch Z 71.0\ndivider A top sits at the notch floor Y %.1f\nlid pinch tabs: left (12 V + pump, 4 wires) gap 2.0,\nright (60 V DROK, 2 to 3x 16 AWG) gap 2.7" % (_pw["w"], _pc, _pc - _ph, _pc + _ph, E.PART_TOP), size=19)
_ut = Pbo((_ux, (E.USB_FLOOR_Y + RIM) / 2, 62.0))
S.callout(_ut, (Pbo((_ux, 370, 62))[0] - 120, lab_y), "USB-B (Uno), plug in from below\n20.0 wide (X) x %.1f deep from rim\ncentre X %.2f, floor Y %.1f, sill Z %.2f" % (RIM - E.USB_FLOOR_Y, _ux, E.USB_FLOOR_Y, E.USB_SILL_Z), size=19)

# LEFT and RIGHT walls
ys0 = lab_y + 160 + 280
imgl, pxl = crop_render(B, "#f0a35e", Cam((-1, 0, 0), up=(0, 0, 1)), 900, 1500)
Pl, bl = S.place(imgl, pxl, 700, ys0 + 80, 1.0)
xl, yl, wl, hl = bl
S.ax.text(xl + wl / 2, ys0, "LEFT WALL (-X), Logic side\nviewed from -X.  +Z up; rim (+Y) at RIGHT edge", fontsize=23, fontweight="bold", ha="center", va="center", color="#1c3d5a", linespacing=1.3)
S.note(xl + wl + 520, yl + 120, "Solid left wall: no cutouts\n(Pico micro-USB cutout removed;\nflash the Pico by pulling the board)", 19, ha="center", color="#0b2545", weight="bold")

imgr, pxr = crop_render(B, "#f0a35e", Cam((1, 0, 0), up=(0, 0, 1)), 900, 1500)
Pr, br = S.place(imgr, pxr, 2700, ys0 + 80, 1.0)
xr, yr, wr, hr = br
S.ax.text(xr + wr / 2, ys0, "RIGHT WALL (+X), Uno side\nviewed from +X.  +Z up; rim (+Y) at RIGHT edge", fontsize=23, fontweight="bold", ha="center", va="center", color="#1c3d5a", linespacing=1.3)
_yz = E.PORTS["ystep"]["c"]; _yw = E.PORTS["ystep"]["w"]
_yf = E.PORTS["ystep"].get("floor", RIM-12)
tint(Pr, [(240, _yf, _yz - _yw/2), (240, RIM, _yz - _yw/2), (240, RIM, _yz + _yw/2), (240, _yf, _yz + _yw/2)])
ys_ = Pr((240.0, (_yf + RIM) / 2, _yz))
S.callout(ys_, (xr + wr + 480, yr + hl * 0.62), "Y stepper 4-core (lowered to match\nflipped CNC Shield stepper pins)\n%.1f wide (Z) x %.1f deep from rim\ncentre Z %.1f (Z %.2f to %.2f)\ncuts in to X 231.0, floor Y 369.4\nlid pinch tab leaves 3.4 gap" % (_yw, RIM - _yf, _yz, _yz - _yw/2, _yz + _yw/2), size=19, ha="center")

S.save(OUT + "r3_17a_cutouts_labeled.png")
print("bottom", bbo, "left", bl, "right", br, "lab_y", lab_y, "ys0", ys0)

print("plan", bp, "back", bb, "iso", bi, "top", bt, "wall_top", wall_top)
