import math
"""Rev 3.3 enclosures (Logic r3_13/14, Power r3_11/12, Uno + CNC shield r3_15a/b), ears, spool riser, fairlead bridge, rear T-plate helper.
Every enclosure is built directly in the engineering frame (X right, Y rear, Z up). 'up' is the lid axis: boxes up='y' (lateral a=X, b=Z), Uno up='z' (a=X, b=Y).
Wires lie in open-topped U-slots in the base walls; the lid carries a matching tooth per slot (strain relief), an outside clamp block lengthens the clamp."""
import sys, math
sys.path.insert(0, "project files")
from r3_lib import *
from r3_lib import _ccw

W_, FL_, BLK, LID_T, SKIRT, LIPD, SO_H, BT = 2.8, 2.4, 3.0, 3.0, 6.0, 2.5, 10.6, 1.6
TH_ = 48.0

def wb(up, a0, a1, b0, b1, u0, u1):
    return box(a0, a1, u0, u1, b0, b1) if up == "y" else box(a0, a1, b0, b1, u0, u1)
def cu(up, d, u0, u1, a, b, seg=48):
    return cyl_y(d, u0, u1, a, b, seg) if up == "y" else cyl_z(d, u0, u1, a, b, seg)
def prism_au(up, pts, b0, b1):
    """polygon [(a,u)] extruded along b from b0 to b1"""
    m = Manifold.extrude(CrossSection([_ccw(pts)]), b1 - b0)          # (a,u) plane, extruded along +z
    if up == "y": return m.translate([0, 0, b0])                       # a=x, u=y, b=z
    return m.transform([[1, 0, 0, 0], [0, 0, 1, b0], [0, 1, 0, 0]])    # a=x, u=z, b=y  (x,y,z) -> (a, b+, u)

class Enc:
    def __init__(s, up, ac, bc, CXa, CYb, u0, H, slots, LD=8.0):
        s.up, s.ac, s.bc, s.ia, s.ib, s.u0, s.H, s.slots = up, ac, bc, CXa / 2, CYb / 2, u0, H, slots
        s.LD = LD
        s.OA, s.OB = s.ia + W_, s.ib + W_
        s.LA, s.LB = s.OA + 2.0, s.OB + 2.0
        s.rim = u0 + H
    def lugs(s):
        return [(s.ac + sa * s.LA, s.bc + sb * s.LB) for sa in (-1, 1) for sb in (-1, 1)]
    # slot box in world: side, t (coord along the wall), half width h, wall-normal range, up range
    def _sb(s, side, t, h, n0, n1, u0, u1):
        """n0..n1 = distances from the cavity centre along the outward normal"""
        if side[0] == "a":
            sg = 1 if side[1] == "+" else -1; lo, hi = sorted((s.ac + sg * n0, s.ac + sg * n1))
            return wb(s.up, lo, hi, t - h, t + h, u0, u1)
        sg = 1 if side[1] == "+" else -1; lo, hi = sorted((s.bc + sg * n0, s.bc + sg * n1))
        return wb(s.up, t - h, t + h, lo, hi, u0, u1)
    def standoffs(s, holes, so_h=SO_H):
        m = None
        for (a, b) in holes:
            p = cu(s.up, 5.5, s.u0 + FL_ - 0.2, s.u0 + FL_ + so_h, a, b, 48) - cu(s.up, 2.75, s.u0 + FL_ + 1.0, s.u0 + FL_ + so_h + 1, a, b, 24)  # Rev 3.4: 2.75 pilot
            m = p if m is None else m + p
        return m
    def base(s, holes=None, so_h=SO_H, ledges=True):
        up = s.up
        m = wb(up, s.ac - s.OA, s.ac + s.OA, s.bc - s.OB, s.bc + s.OB, s.u0, s.rim)
        for (a, b) in s.lugs(): m += cu(up, s.LD, s.u0, s.rim, a, b)
        for sl in s.slots:
            h = sl["w"] / 2 + 2.5
            m += s._sb(sl["side"], sl["t"], h, s.ia + W_ - 0.01 if sl["side"][0] == "a" else s.ib + W_ - 0.01, (s.ia if sl["side"][0] == "a" else s.ib) + W_ + BLK, s.u0, s.rim)
        m -= wb(up, s.ac - s.ia, s.ac + s.ia, s.bc - s.ib, s.bc + s.ib, s.u0 + FL_, s.rim + 1)
        for sl in s.slots:
            ni = s.ia if sl["side"][0] == "a" else s.ib
            m -= s._sb(sl["side"], sl["t"], sl["w"] / 2, ni - 1.0, ni + W_ + BLK + 1.0, sl["ub"], s.rim + 1)
        for (a, b) in s.lugs(): m -= cu(up, M3T, s.rim - 14.0, s.rim + 1, a, b, 32)
        if holes:
            m += s.standoffs(holes, so_h)
            if ledges:
                zt = s.u0 + FL_ + so_h + BT + 2.0
                for sa in (-1, 1):
                    for sb in (-1, 1):
                        a0, a1 = sorted((s.ac + sa * 35.2, s.ac + sa * 36.2)); b0, b1 = sorted((s.bc + sb * 19.0, s.bc + sb * 26.2))
                        m += wb(up, a0, a1, b0, b1, s.u0 + FL_ - 0.2, zt)
                        a0, a1 = sorted((s.ac + sa * 29.0, s.ac + sa * 36.2)); b0, b1 = sorted((s.bc + sb * 25.2, s.bc + sb * 26.2))
                        m += wb(up, a0, a1, b0, b1, s.u0 + FL_ - 0.2, zt)
        return m
    def lid(s, extra_cut=None):
        up = s.up; r0 = s.rim
        pl = wb(up, s.ac - s.LA, s.ac + s.LA, s.bc - s.LB, s.bc + s.LB, r0, r0 + LID_T)
        for (a, b) in s.lugs(): pl += cu(up, s.LD, r0, r0 + LID_T, a, b)
        for sl in s.slots:
            ni = s.ia if sl["side"][0] == "a" else s.ib
            pl += s._sb(sl["side"], sl["t"], sl["w"] / 2 + 3.1, ni + W_ - 0.3, ni + W_ + BLK + 0.6, r0, r0 + LID_T)
        for (a, b) in s.lugs(): pl -= cu(up, M3, r0 - 1, r0 + LID_T + 1, a, b, 32)
        sk = wb(up, s.ac - s.LA, s.ac + s.LA, s.bc - s.LB, s.bc + s.LB, r0 - SKIRT, r0) - wb(up, s.ac - s.OA - 0.4, s.ac + s.OA + 0.4, s.bc - s.OB - 0.4, s.bc + s.OB + 0.4, r0 - SKIRT - 1, r0 + 1)
        for (a, b) in s.lugs(): sk -= cu(up, s.LD + 1.2, r0 - SKIRT - 1, r0 + 1, a, b)
        for sl in s.slots:
            ni = s.ia if sl["side"][0] == "a" else s.ib
            sk -= s._sb(sl["side"], sl["t"], sl["w"] / 2 + 3.1, ni, ni + W_ + BLK + 3.0, r0 - SKIRT - 1, r0 + 0.5)
        lip = wb(up, s.ac - s.ia + 0.3, s.ac + s.ia - 0.3, s.bc - s.ib + 0.3, s.bc + s.ib - 0.3, r0 - LIPD, r0 + 0.1) - wb(up, s.ac - s.ia + 2.3, s.ac + s.ia - 2.3, s.bc - s.ib + 2.3, s.bc + s.ib - 2.3, r0 - LIPD - 1, r0 + 1)
        m = pl + sk + lip
        for sl in s.slots:
            ni = s.ia if sl["side"][0] == "a" else s.ib
            m += s._sb(sl["side"], sl["t"], sl["w"] / 2 - 0.25, ni + 0.1, ni + W_ + BLK - 0.1, sl["tip"], r0 + 0.01)
        if extra_cut: m = extra_cut(m)
        return m

def ear_xz(x_hole, z_hole, x_from, z_from, y0=BOX_Y0, t=3.4, w=10.0):
    """flat mounting ear on the box floor plane (Y 350..353.4): from the box wall (x_from, z_from) to the M3 hole, rounded end, hole d3.4"""
    xa, za = x_hole, z_hole
    if abs(x_hole - x_from) >= abs(z_hole - z_from):
        x0, x1 = sorted((x_from, x_hole)); m = box(x0, x1, y0, y0 + t, za - w / 2, za + w / 2) + cyl_y(w, y0, y0 + t, xa, za, 48)
    else:
        z0, z1 = sorted((z_from, z_hole)); m = box(xa - w / 2, xa + w / 2, y0, y0 + t, z0, z1) + cyl_y(w, y0, y0 + t, xa, za, 48)
    return m - cyl_y(M3, y0 - 1, y0 + t + 1, xa, za, 32)

# ------------------------------------------------------------------ Logic / Power boxes
def _sl(side, t, env, y=YP):
    w = 2 * env + 1.0 if env > 1.5 else 2 * env + 0.6
    return dict(side=side, t=t, w=w, ub=y - env - 0.2, tip=y + env + 0.05)
LOGIC_SLOTS = [_sl("a+", Z_GATE, 1.05), _sl("a+", Z_SENSE, 0.8), _sl("b+", 80.0, 1.6)]
POWER_SLOTS = [_sl("a-", Z_GATE, 1.05), _sl("a-", Z_SENSE, 0.8), _sl("b-", PAD_X, 2.0), _sl("b-", 172.2, 2.0, 386.0)]
EAR_HOLE2 = 82.0
def logic_holes(): return [(LBOX["ac"] + sa * 32.0, LBOX["bc"] + sb * 22.0) for sa in (-1, 1) for sb in (-1, 1)]
def power_holes(): return [(PBOX["ac"] + sa * 32.0, PBOX["bc"] + sb * 22.0) for sa in (-1, 1) for sb in (-1, 1)]
LE = Enc("y", LBOX["ac"], LBOX["bc"], 72.0, 52.0, BOX_Y0, LBOX["H"], LOGIC_SLOTS, LD=7.0)
PE = Enc("y", PBOX["ac"], PBOX["bc"], 72.0, 52.0, BOX_Y0, PBOX["H"], POWER_SLOTS, LD=7.0)

# ---- Rev 3.3b integrated rear T-bracket (new frame). Plate Y 340..345 flush on the rear faces of column and beam, in the same plane as the box floor (first layers on the bed).
# Logic: wing along the beam to the LEFT of the box (2 M3 into the beam rear T-slot, Z 138), stem down the column BELOW the box (2 M3 into the column rear T-slot, X 72), strap joins them along the box left wall.
# Power: mirror (column R at X 228, wing to the RIGHT).
BRK = {
 "logic": dict(wing=(37.5, 61.0, 126.0, 148.0), strap=(54.0, 61.0, 62.0, 148.0), stem=(54.0, 84.0, 62.0, 86.5), beam=[(43.0, 138.0), (53.5, 138.0)], col=[(72.0, 68.0), (72.0, 80.0)]),
 "power": dict(wing=(236.6, 258.5, 126.0, 148.0), strap=(236.6, 244.0, 62.0, 148.0), stem=(216.0, 244.0, 62.0, 86.5), beam=[(244.0, 138.0), (254.5, 138.0)], col=[(228.0, 68.0), (228.0, 80.0)]),
}
def bracket(k):
    b = BRK[k]; y0, y1 = BR_FLOOR_Y, BR_FLOOR_Y + BRK_T
    m = None
    for key in ("wing", "strap", "stem"):
        x0, x1, z0, z1 = b[key]; p = box(x0, x1, y0, y1, z0, z1)
        m = p if m is None else m + p
    for (x, z) in b["beam"] + b["col"]: m -= cyl_y(M3, y0 - 1, y1 + 1, x, z, 32)
    return m

def _mv(m): return m.translate(list(BOX_SHIFT))

def build_13():
    m = LE.base(logic_holes())
    # Pico USB window on the +X (facing) wall, Z 150 +- 7, 45 deg chamfer top (design frame)
    z0 = 150.0; pts = []
    for x in (LE.ac + LE.ia - 1.0, LE.ac + LE.ia + W_ + 0.5):
        for (dz, y) in [(-7, 371.6), (7, 371.6), (7, 378.6), (4, 381.6), (-4, 381.6), (-7, 378.6)]: pts.append((x, y, z0 + dz))
    m -= Manifold.hull_points(pts)
    return _mv(m) + bracket("logic")
def build_14(): return _mv(LE.lid())
def build_11():
    m = PE.base(power_holes())
    # three 48 deg louvers (support free) in the -X wall above the gate slot (design frame)
    xi, xo = PE.ac - PE.ia, PE.ac - PE.OA
    tn = math.tan(math.radians(TH_))
    for yc in (379.0, 385.0, 391.0):
        pts = [(xo - 0.5, yc - 0.5 * tn - 1.0), (xi + 0.5, yc + (W_ + 0.5) * tn - 1.0), (xi + 0.5, yc + (W_ + 0.5) * tn + 1.0), (xo - 0.5, yc - 0.5 * tn + 1.0)]
        m -= prism_au("y", pts, 145.0, 157.0)
    return _mv(m) + bracket("power")
def build_12(): return _mv(PE.lid())

# ------------------------------------------------------------------ Uno + CNC shield V3 enclosure (up = Z)
# Rev 3.5b (Dec 24 2026): walls raised 8 mm (rim Z 38 -> 46); front stepper slots removed; one 12 mm open-top
# stepper exit on the far +Y wall at X 5.5 with zip-tie holes beside it (+X wall solid); USB-B windows recentred.
UE_SLOTS = [dict(side="b+", t=5.5, w=12.0, ub=38.0, tip=43.0)]   # Rev 3.5c: stepper exit moved to the far +Y wall, centred between the X and Y motor headers   # old a- 12 V slot removed: its clamp block intruded into the USB plug path
UE = Enc("z", -5.0, 392.0, 87.0, 64.0, -5.0, 51.0, UE_SLOTS)
USB_YC = 365.3 + 38.1          # real Uno R3 USB-B centre (board y 38.1)
USB_HW = 9.0                  # half width: 18.0 mm opening
USB_Z0, USB_ZS, USB_ZA = 4.5, 21.0, 30.0   # sill, start of 45 deg gable, apex
def usb_window(m, x0, x1):
    pts = []
    for x in (x0, x1):
        for (dy, z) in [(-USB_HW, USB_Z0), (USB_HW, USB_Z0), (USB_HW, USB_ZS), (0.0, USB_ZA), (-USB_HW, USB_ZS)]:
            pts.append((x, USB_YC + dy, z))
    return m - Manifold.hull_points(pts)
def build_15a():
    from r3_lib import UNO_X0, UNO_Y0, UNO_Z0, UNO_HOLES
    m = UE.base(None)
    for hx, hy in UNO_HOLES:
        x, y = UNO_X0 + hx, UNO_Y0 + hy
        m += cyl_z(7.0, UE.u0 + FL_ - 0.2, UNO_Z0, x, y)
        m -= cyl_z(2.75, UNO_Z0 - 6.0, UNO_Z0 + 0.1, x, y)   # Rev 3.4: 2.75 pilot for M3x4 self-thread
    for (a, b) in UE.lugs():                                                        # bench screw holes: blind bore with a 45 deg cone ceiling (no flat bridge)
        m -= cyl_z(4.5, UE.u0 - 1, UE.u0 + 9.0, a, b, 32)
        m -= Manifold.cylinder(2.25, 2.25, 0.0, 32).translate([a, b, UE.u0 + 9.0])
    # USB-B window in the -X wall (partition to the 12 V bay), centred on the real USB-B
    m = usb_window(m, UE.ac - UE.ia - W_ - 0.5, UE.ac - UE.ia + 1.0)
    # zip-tie strain relief holes beside the +Y stepper exit (horizontal along Y, through wall and outside clamp block)
    for xx in (-3.0, 14.0):
        m -= cyl_y(3.0, 420.0, 432.0, xx, 41.0, 24)
    return bay_base(m)
def build_15b():
    def vents(m):
        for xc_ in (-7.5, 9.5):
            for dx in (-4.0, 0.0, 4.0):
                m -= box(xc_ + dx - 1.25, xc_ + dx + 1.25, 385.5, 405.0, UE.rim - 1, UE.rim + LID_T + 1)
        return m
    return bay_lid(UE.lid(vents))

# ------------------------------------------------------------------ centre spool: slab on the beam rear T-slot, riser in the lane, M8 axle along Y

# ------------------------------------------------------------------ 12 V dual-post distribution bay on the -X side of the Uno enclosure
# Rev 3.5b: posts spread to Y 364 (+12V) and Y 420 (GND), 56 mm apart; hex nut traps replaced by recessed bottom
# counterbores for M3 socket head cap screws inserted from below; old-lug removal holes (dia 8.2) deleted; solid floor;
# open-top 12 V cable exit U-slot in the bay -X wall.
from r3_lib import _ccw
# bay outer X -80..-51.3, Y 351.2..432.8 (footprint unchanged)
BX0, BX1 = -80.0, -51.3
BY0, BY1 = 351.2, 432.8
IX0, IX1 = -77.2, -51.3     # cavity X (outer wall 2.8)
PX = -64.5
PY = (364.0, 420.0)        # 56 mm apart
PAD_TOP = 2.2
BAY_TOP = 46.0             # = UE.rim after the 8 mm raise
CB_D, CB_DEPTH = 6.2, 4.2   # bottom counterbore for M3 SHCS head (5.5 x 3.0)
EXIT_Y0, EXIT_Y1, EXIT_FLOOR = 368.0, 387.0, 37.0   # 12 V cable exit U-slot, 19 wide, floor 9 below rim
def label(text, cx, cy, size=4.0, h=0.6, z0=PAD_TOP - 0.05):
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = tp.to_polygons()
    from shapely.geometry import Polygon
    acc = None
    for pp in polys:
        if len(pp) < 3: continue
        g = Polygon(pp).buffer(0)
        acc = g if acc is None else acc.symmetric_difference(g)
    regs = list(acc.geoms) if hasattr(acc, "geoms") else [acc]
    cont = []
    for g in regs:
        cont.append(_ccw([tuple(p) for p in g.exterior.coords]))
        for hh in g.interiors:
            hp = [tuple(p) for p in hh.coords]
            cont.append(hp if _ccw(hp) != hp else hp[::-1])
    cs = CrossSection(cont)
    ext = cs.bounds()
    cs = cs.translate([cx - (ext[0] + ext[2]) / 2, cy - (ext[1] + ext[3]) / 2])
    return Manifold.extrude(cs, h).translate([0, 0, z0])

def bay_base(m):
    # outer shell
    shell_ = box(BX0, -48.5, BY0, BY1, -5.0, BAY_TOP)
    shell_ -= box(IX0, -48.5, BY0 + 2.8, BY1 - 2.8, -2.6, BAY_TOP + 1.0)
    m = m + shell_
    # Rev 3.5b: the old left lid lugs stay in place (inside the bay end walls); the dia 8.2 removal cuts that left
    # two big through holes at (-53.3, 355.2) and (-53.3, 428.8) are gone.
    for (lx, ly) in ((-76.0, 355.2), (-76.0, 428.8)):
        m += cyl_z(8.0, -5.0, BAY_TOP, lx, ly)
        m -= cyl_z(4.5, -6.0, 4.0, lx, ly, 32)
        m -= Manifold.cylinder(2.25, 2.25, 0.0, 32).translate([lx, ly, 4.0])
    # fill the blind bench-screw bores of the two old left lugs (sealed voids otherwise); floor stays solid
    for (lx, ly) in ((-53.3, 355.2), (-53.3, 428.8)):
        m += cyl_z(4.6, -5.0, 6.3, lx, ly, 32)
    # posts: solid pads, 3.3 through bore, recessed bottom counterbore for the M3 SHCS head
    for py in PY:
        m += cyl_z(16.0, -2.7, PAD_TOP, PX, py)
        m -= cyl_z(3.3, -6.0, PAD_TOP + 1, PX, py, 32)
        m -= cyl_z(CB_D, -5.1, -5.0 + CB_DEPTH, PX, py, 48)
    # divider between posts
    m += box(IX0, -51.3, 391.0, 393.0, PAD_TOP - 0.1, 35.2)
    # USB window through the bay outer wall, centred on the real USB-B
    m = usb_window(m, BX0 - 0.5, IX0 + 0.5)
    # 12 V cable exit: open-top U-slot in the bay -X wall
    m -= box(BX0 - 1.0, IX0 + 1.0, EXIT_Y0, EXIT_Y1, EXIT_FLOOR, BAY_TOP + 1.0)
    m += label("+12V", PX, 356.9, size=3.0)
    m += label("GND", PX, 427.4, size=3.0)
    return m
def bay_lid(m):
    m = m + box(BX0 - 3.0, -51.3, BY0 - 3.0, BY1 + 3.0, BAY_TOP, BAY_TOP + 3.0)
    # skirt outside the bay walls
    sk = box(BX0 - 3.0, -51.3, BY0 - 3.0, BY1 + 3.0, BAY_TOP - 6.0, BAY_TOP) - box(BX0 - 0.4, -48.0, BY0 - 0.4, BY1 + 0.4, BAY_TOP - 7.0, BAY_TOP + 0.1)
    m = m + sk
    # old left skirt segment now lies inside the bay: remove it
    m -= box(-55.0, -51.3, 353.0, 431.0, BAY_TOP - 7.0, BAY_TOP)
    for (lx, ly) in ((-76.0, 355.2), (-76.0, 428.8)):
        m += cyl_z(8.0, BAY_TOP, BAY_TOP + 3.0, lx, ly)
        m -= cyl_z(3.4, BAY_TOP - 11.0, BAY_TOP + 4.0, lx, ly, 32)
    # tooth closing the 12 V cable exit down to Z 41.5 (leaves 4.5 mm above the slot floor)
    m += box(BX0 - 0.2, IX0 + 0.1, EXIT_Y0 + 0.3, EXIT_Y1 - 0.3, 41.5, BAY_TOP + 0.01)
    # open the skirt over the exit slot
    m -= box(BX0 - 3.5, BX0 + 0.3, EXIT_Y0, EXIT_Y1, BAY_TOP - 6.5, BAY_TOP + 0.01)
    return m
