"""Rev 3 shared constants and helpers. Frame: X right, Y rear, Z up (mm). Nominal pose: wire X=165, table front-bar Y=97."""
import math
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, Mesh
SEG = 96
OUT = "./"
M3, M3T, M5, M8 = 3.4, 2.6, 5.5, 8.2

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def cyl_z(d, z0, z1, x, y, seg=SEG):
    return Manifold.cylinder(z1 - z0, d / 2, d / 2, seg).translate([x, y, z0])
def cyl_x(d, x0, x1, y, z, seg=SEG):
    return Manifold.cylinder(x1 - x0, d / 2, d / 2, seg).rotate([0, 90, 0]).translate([x0, y, z])
def cyl_y(d, y0, y1, x, z, seg=SEG):
    return Manifold.cylinder(y1 - y0, d / 2, d / 2, seg).rotate([-90, 0, 0]).translate([x, y0, z])
def _tear_tri(r, ax, ay, cx, cy):
    """triangle that turns a circle (radius r, centre cx, cy) into a teardrop pointing along the unit vector (ax, ay) (apex 45 deg roof)"""
    k = r / math.sqrt(2.0); px, py = -ay, ax
    return [(cx + ax * r * math.sqrt(2.0), cy + ay * r * math.sqrt(2.0)), (cx + ax * k + px * k, cy + ay * k + py * k), (cx + ax * k - px * k, cy + ay * k - py * k)]
def tear_y(d, y0, y1, x, z, ax=1.0, az=0.0, seg=SEG):
    """horizontal hole along Y, teardrop pointing along (ax, az) in the XZ plane (printed-up direction)"""
    return cyl_y(d, y0, y1, x, z, seg) + prism_xz(_tear_tri(d / 2.0, ax, az, x, z), y0, y1)
def tear_z(d, z0, z1, x, y, ax=1.0, ay=0.0, seg=SEG):
    """vertical hole along Z, teardrop pointing along (ax, ay) in the XY plane (printed-up direction)"""
    return cyl_z(d, z0, z1, x, y, seg) + Manifold.extrude(CrossSection([_ccw(_tear_tri(d / 2.0, ax, ay, 0.0, 0.0))]), z1 - z0).translate([x, y, z0])
def _ccw(pts):
    a = sum(pts[i][0]*pts[(i+1)%len(pts)][1] - pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    return pts if a > 0 else list(reversed(pts))
def prism_yz(pts, x0, x1):
    """polygon [(y,z)] extruded along X from x0 to x1"""
    m = Manifold.extrude(CrossSection([_ccw(pts)]), x1 - x0)
    return m.transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])
def prism_xz(pts, y0, y1):
    """polygon [(x,z)] extruded along Y from y0 to y1"""
    m = Manifold.extrude(CrossSection([_ccw(pts)]), y1 - y0).rotate([90, 0, 0])
    return m.translate([0, y1, 0])
def hexprism_z(af, z0, z1, x=0.0, y=0.0):
    R = af / math.sqrt(3.0)
    pts = [(x + R*math.cos(math.radians(90+60*i)), y + R*math.sin(math.radians(90+60*i))) for i in range(6)]
    return Manifold.extrude(CrossSection([pts]), z1 - z0).translate([0, 0, z0])
def cone_z(r0, r1, z0, z1, x, y, seg=SEG):
    return Manifold.cylinder(z1 - z0, r0, r1, seg).translate([x, y, z0])
def to_tm(m):
    me = m.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)
def from_tm(tm):
    return Manifold(Mesh(vert_properties=np.asarray(tm.vertices, dtype=np.float32), tri_verts=np.asarray(tm.faces, dtype=np.uint32)))
def tube_x(od, idia, x0, x1, y, z, seg=48):
    return cyl_x(od, x0, x1, y, z, seg) - cyl_x(idia, x0 - 1, x1 + 1, y, z, seg)
def tube_y(od, idia, y0, y1, x, z, seg=48):
    return cyl_y(od, y0, y1, x, z, seg) - cyl_y(idia, y0 - 1, y1 + 1, x, z, seg)
def hole_pcd_y(m, y0, y1, xc, zc, r=8.0, d=M3):
    for a in (45, 135, 225, 315):
        m = m - cyl_y(d, y0, y1, xc + r*math.cos(math.radians(a)), zc + r*math.sin(math.radians(a)))
    return m
def hole_pcd_x(m, x0, x1, yc, zc, r=8.0, d=M3):
    for a in (45, 135, 225, 315):
        m = m - cyl_x(d, x0, x1, yc + r*math.cos(math.radians(a)), zc + r*math.sin(math.radians(a)))
    return m

# ---------------- Rev 3 PORTRAIT-tank geometry (frame 300 x 340, tank rotated 90 deg) ----------------
# base frame: bar_F/bar_Rr run full 300 in X (X 0..300), bar_L/bar_R (300 uncut) butt between them (Y 20..320)
# clear interior: 260 in X (20..280), 300 in Y (20..320)
FR_X, FR_Y = 300.0, 340.0
XC = 150.0                       # tank centre X = nominal wire X
TX, TY = 150.0, 166.3            # tank centre (Rev 3.3c: +0.5 mm vs v1 rim so the rear lip of the print coordinator's v4 rim stays at Y 286.5 and the stem still hugs it)
LIP_X0, LIP_X1 = TX - 94.0, TX + 94.0          # rim lip opening in X (portrait), the print coordinator's v4 rim (v1 was 94.5)
Y_FRONT_LIP, RIM_LIP_Y = TY - 120.2, TY + 120.2  # rim lip opening in Y (portrait), v4 rim (v1 was 120.7)
TANK_TOP_Z, RIM_TOP_Z = 100.4, 102.8
BAR_TOP, CAR_TOP, SHAFT_Z = 20.0, 33.0, 45.0
BX0, BX1, ZB0, ZB1 = 0.0, 300.0, 128.0, 148.0
YB = 330.0                       # X-beam centre Y (beam Y 320..340 on bar_Rr)
BRG_D, BRG_W = 22.0, 7.0
PUL_D, PUL_W, PUL_GROOVE = 22.0, 7.0, 1.0
R_WIRE_BRG, R_WIRE_PUL = 11.0, 10.0
Z_BRG_F = 17.5
Z_WIRE_LOW = Z_BRG_F - R_WIRE_BRG      # 6.5
Z_PUL_R = Z_WIRE_LOW + R_WIRE_PUL      # 16.5
Y_RET = RIM_LIP_Y - 5.3          # 281.2 return wire / stem
STEM_Y0, STEM_Y1 = Y_RET + 1.8, Y_RET + 5.0   # stem 283.0..286.2 (0.3 mm inside the rear lip)
J_Z0, ARCH_Z0, ARCH_Z1 = 1.5, 106.0, 120.0
HEX_AF, HEX_H, TIP_L, POCKET_AF, POCKET_D, TH = 5.98, 3.0, 5.5, 6.20, 3.0, 5.0   # Rev 3.8: coupon-tested MK8 (5.98 hex -> 6.20 AF pocket, 1.5 mm seat, 5.0 M6 thread)
SP_FL_D, SP_W, SP_BARREL_D, SP_BORE = 48.0, 32.0, 24.0, 10.0
SP_FELT, SP_WASH, SP_NUT, CHEEK_T = 2.0, 1.6, 6.5, 5.0

# ---------------- Rev 3 geometry decisions ----------------
FRONT_BAR_T = 16.0               # front clamp bar depth (Y)
PART_EDGE = 17.5                 # part front edge behind front-bar front face
YT_MIN = 45.0                    # table front face limit (front wall inner ~43.3 at ledge height + 1.6 + margin)
REAR_CLEAR = 3.7                 # part rear edge to stem ribs (ribs start 2.2 before Y_RET, 1.5 mm to the part)
D_CUT = ((Y_RET - REAR_CLEAR) - PART_EDGE - YT_MIN) / 2.0   # 107.5 max part depth in Y
YW = YT_MIN + PART_EDGE + D_CUT  # 170.0 fixed cutting-wire Y
YT_MAX = YW - PART_EDGE          # 152.5
YT_NOM = 0.5 * (YT_MIN + YT_MAX) # 98.75
SIDE_BAR_L = 120.0
Y_BRG_F = YW + R_WIRE_BRG        # 181.0
Y_PUL_R = Y_RET - R_WIRE_PUL     # 271.2
LZ0, LZ1 = 33.0, 41.0            # table ledge
TB_X0, TB_X1 = 56.2, 243.8   # table outer X (unchanged from Rev 3.3; 0.7 mm inside the v1 lips, 0.2 mm inside the print coordinator's v4 lips at 56.0 / 244.0)
LEG_W, BAR_W = 7.0, 16.0
BL_OVER = 7.5                    # blank overlap on each side ledge
BL_X0, BL_X1 = TB_X0 + BAR_W - BL_OVER, TB_X1 - BAR_W + BL_OVER   # 65.2..234.8
CL_W = 9.0                       # strap clamp width (X)
CL_XC = (BL_X0 + 3.5, BL_X1 - 3.5)   # front strap clamp centres
XW_MIN, XW_MAX = 74.0, 223.0     # wire travel (verified by audit)
NOZ_TIP_Z = 94.0   # Rev 3.8: nozzle lowered 1.0 mm in boss (1.5 mm seat, tip protrudes 4.0 mm below Z 98)
LEDGE_Z = NOZ_TIP_Z + TIP_L
GUIDE_TIP_Z = 140.0
G_LEDGE_Z = GUIDE_TIP_Z + TIP_L
PL_Z0, PL_Z1 = 161.0, 167.0      # saddle plate on the X car
H_Y0, H_Y1 = Y_RET + 10.8, Y_RET + 18.8   # hanger plate 292..300
H_Z0, H_Z1 = 104.0, 228.0
ARM_Z0, ARM_Z1 = 188.0, 228.0    # upper arm 40 tall (was 24)
ARM_Y0 = YW - 40.0               # 130
SP_Y, SP_Z = YW - 18.0, ARM_Z0 - 38.0
YOKE_X0 = -(SP_W/2 + SP_FELT + SP_WASH + 0.15)
YOKE_X1 = SP_W/2 + SP_WASH + SP_FELT + SP_NUT + 0.15
YOKE_Y0, YOKE_Y1 = YW - 38.35, YW - 3.35
TK_Y, TK_Z, TK_R = Y_RET - 14.0, 136.0, 14.0   # Rev 3.6g: lowered 14 mm for 3rd M3 screw on r3_08

# ---------------- Rev 3.1 benchtop electronics (stationary, behind the rear frame) ----------------
MOT_Y_LEN, MOT_X_LEN = 48.0, 34.0            # the designer's actual motors: tall NEMA17 on Y, short on X
PSU = dict(x0=52.0, x1=267.0, y0=352.0, y1=467.0, z0=-5.0, z1=45.0)   # DROK 0-60 V 8 A, 215 x 115 x 50, front panel faces +Y (rear)
BENCH_Z = -5.0
TRAY = dict(x0=-45.0, x1=41.0, y0=357.0, y1=427.0, z0=-5.0, z1=-1.0)  # r3_15 Uno + CNC shield tray
UNO_X0, UNO_Y0, UNO_Z0 = -37.5, 365.3, 6.0                            # Uno PCB lower-left corner (USB end faces -X) and PCB bottom Z
UNO_HOLES = [(13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56)]

# ---------------- Rev 3.2: 2020 columns, rear gussets, stationary wire spool ----------------
COL_X = {"L": 72.0, "R": 228.0}           # 2020 column centre X (cut from 1 spare 300 mm bar)
COL_Z0, COL_Z1 = 20.0, 128.0              # clear height between bar_Rr top and beam bottom = 108.0 mm cut length
GUS = {"L": dict(bar=(60.0, 150.0), cx=72.0), "R": dict(bar=(155.0, 255.0), cx=228.0)}
Z_RUN = 180.0                             # horizontal wire plane (groove plane of F1, F2)
F_R, F_W = 5.0, 4.0                       # 623 V-groove pulley: R 5, width 4
F1 = (284.0, 316.0)                       # stationary fairlead pulley centre (X, Y)
F2_DX, F2_Y = 5.0, 306.0                  # carriage pulley centre = (wx + 5, 306)
Y_RUN = F1[1] - F_R                       # 311 wire run line along X
F3_Y, F3_Z = YW + F_R, Z_RUN - F_R        # 175 / 175 horizontal-axis pulley above the guide
NH_Y = (YW + 16.0, YW + 28.0)             # 08c / 08d plate bolts (186, 198)
SHELF = dict(x0=268.0, x1=300.0, y0=306.0, y1=445.0, z0=158.0, z1=164.0)
SPOOL = dict(xs=289.0, y=428.0, z=198.0, r_mid=18.0)   # stationary spool axle (along X); wire leaves the bottom tangent at mid-layer radius -> Z 180
CRADLE = dict(x0=262.0, x1=322.0, y0=410.0, y1=446.0, z0=164.0, z1=169.0)

# ---------------- Rev 3.3: rear T-plates (no gussets), centre spool, enclosures, slanted resistor ----------------
BOX_Y0 = 350.0                       # enclosure floor plane (rear of the rear T-plates, 5 mm air gap, mounted on ears + 10 mm spacers)
BOX_Z = 138.0                        # beam rear T-slot height = enclosure centre height
LBOX = dict(ac=105.0, bc=BOX_Z, H=33.0)
PBOX = dict(ac=204.6, bc=BOX_Z, H=47.0)
YP = 377.6                           # wire plane above the terminals / through the U-slots
PAD_X = 179.45                       # Power Board pad column (board rotated 180 deg, pads face the Logic box)
Z_GATE, Z_SENSE = 137.0, 127.0       # cross-gap U-slot heights (both facing walls)
# ---- Rev 3.3e: supply spool rides on the X carriage directly above the MGN12H (axle along X, centre X = XC, moves with the carriage) ----
SPOOL_YC, SPOOL_ZC = 336.0, 218.0   # axle: 6 mm behind the block centre (Y 330) so a 60 mm OD spool still clears the hanger plate (Y 300); axle high enough that a 60 mm flange clears the nut tower (Z 185)
SP_R_EMPTY, SP_R_FULL, SP_R_FULL_BIG = 12.0, 23.0, 28.0   # barrel radius, full radius (48 mm OD spool), full radius (60 mm OD spool)
SP_FL_D_BIG = 60.0
SPOOL = dict(xs=XC, y=SPOOL_YC, z=SPOOL_ZC, r_mid=17.5)
def wire_geom(r, Yc=SPOOL_YC, Zc=SPOOL_ZC):
    """planar (Y,Z) internal tangent between the spool layer circle (radius r, wire leaves the bottom) and F3 (wire wraps the upper-front, then drops vertically).
    returns beta (descent angle of the wire, rad), spool contact (Y,Z), F3 contact (Y,Z)"""
    beta = 0.1
    for _ in range(80):
        s, c = math.sin(beta), math.cos(beta)
        beta = math.atan2(Zc - F3_Z - (F_R + r) * c, Yc - F3_Y + (F_R + r) * s)
    s, c = math.sin(beta), math.cos(beta)
    return beta, (Yc + r * s, Zc - r * c), (F3_Y - F_R * s, F3_Z + F_R * c)
_FAN = {}
def wire_fan(gable=False, mx=1.2, mz=1.6, ulim=8.0 * 2, rset=(SP_R_EMPTY, SP_R_FULL_BIG)):
    """flared passage swept by the supply wire for every spool fill level (rset) and axial position (+-ulim), inflated by (mx, mz). gable=True adds a 45 deg roof on the +X side
    (so the hole prints without a flat bridge when X is the print-up axis)"""
    key = (gable, mx, mz, ulim, rset)
    if key in _FAN: return _FAN[key].copy() if hasattr(_FAN[key], "copy") else _FAN[key]
    pts = []; zs = []; zf = []
    for r in rset:
        b, Ps, Pf = wire_geom(r)
        zs.append(Ps[1]); zf.append(Pf[1])
        for u in (-ulim, ulim):
            for dx in (-mx, mx):
                for dz in (-mz, mz):
                    pts.append([XC + u + dx, Ps[0], Ps[1] + dz])
        for dx in (-mx, mx):
            for dz in (-mz, mz):
                pts.append([XC + dx, Pf[0], Pf[1] + dz])
    ys = {}
    if gable:
        hs = (max(zs) - min(zs) + 2 * mz) / 2.0; hf = (max(zf) - min(zf) + 2 * mz) / 2.0
        Ps0 = wire_geom(rset[0])[1][0]; Pf0 = wire_geom(rset[0])[2][0]
        pts.append([XC + ulim + mx + hs, Ps0, (max(zs) + min(zs)) / 2.0]); pts.append([XC + mx + hf, Pf0, (max(zf) + min(zf)) / 2.0])
    hull = trimesh.convex.convex_hull(np.array(pts))
    m = from_tm(hull)
    _FAN[key] = m
    return m
def tear_x(d, x0, x1, y, z, ay=0.0, az=1.0, seg=SEG):
    """horizontal hole along X, teardrop pointing along (ay, az) in the YZ plane (printed-up direction)"""
    return cyl_x(d, x0, x1, y, z, seg) + prism_yz(_tear_tri(d / 2.0, ay, az, y, z), x0, x1)
# Rev 3.3b: Logic and Power boxes are BUILT in the old design frame (floor Y 350, centre Z 138) and then moved by BOX_SHIFT so the floor sits flush on the rear faces of columns and beam (Y 340)
# and the top lugs stay below the carriage skirts (Z 149.5). The bracket plates (5 mm, Y 340..345) are added in the new frame.
BOX_SHIFT = (-6.0, -10.0, -24.0)   # X -6: Logic and Power move apart from the lane centre so the Power wing gets two beam bolts left of p04_X (X 260); Z -24: top lugs Z 148.3 < carriage skirt 149.5
BRK_T = 5.0
BR_FLOOR_Y = 340.0
RES_C = (1.0, 330.0, 20.0)          # Rev 3.4: square, rear-left corner of bar_Rr (X <= 37)
RES_TH = 0.0                        # Rev 3.4: square (0 deg); r3_16 clip removed in Rev 3.8z8, position unchanged
