"""Rev 3 shared constants and helpers. Frame: X right, Y rear, Z up (mm). Nominal pose: wire X=165, table front-bar Y=97."""
import math
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, Mesh
SEG = 96
OUT = "project files"
M3, M3T, M5, M8 = 3.4, 2.6, 5.5, 8.2

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])
def cyl_z(d, z0, z1, x, y, seg=SEG):
    return Manifold.cylinder(z1 - z0, d / 2, d / 2, seg).translate([x, y, z0])
def cyl_x(d, x0, x1, y, z, seg=SEG):
    return Manifold.cylinder(x1 - x0, d / 2, d / 2, seg).rotate([0, 90, 0]).translate([x0, y, z])
def cyl_y(d, y0, y1, x, z, seg=SEG):
    return Manifold.cylinder(y1 - y0, d / 2, d / 2, seg).rotate([-90, 0, 0]).translate([x, y0, z])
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

# ---------------- verified Rev 2 facts reused ----------------
XC = 165.0                       # nominal wire X (tank centre)
Y_FRONT_LIP, RIM_LIP_Y = 57.5, 246.5
TANK_TOP_Z, RIM_TOP_Z = 100.4, 102.8
BAR_TOP, CAR_TOP, SHAFT_Z = 20.0, 33.0, 45.0
BX0, BX1, ZB0, ZB1 = 15.0, 315.0, 128.0, 148.0
YB = 290.0                       # X-beam centre Y (beam Y 280..300)
BRG_D, BRG_W = 22.0, 7.0
PUL_D, PUL_W, PUL_GROOVE = 22.0, 7.0, 1.0
R_WIRE_BRG, R_WIRE_PUL = 11.0, 10.0
Z_BRG_F = 17.5
Z_WIRE_LOW = Z_BRG_F - R_WIRE_BRG      # 6.5
Z_PUL_R = Z_WIRE_LOW + R_WIRE_PUL      # 16.5
Y_RET = 241.2
STEM_Y0, STEM_Y1 = 243.0, 246.2
J_Z0, ARCH_Z0, ARCH_Z1 = 1.5, 106.0, 120.0
HEX_AF, HEX_H, TIP_L, POCKET_AF, POCKET_D, TH = 7.0, 3.0, 3.9, 7.3, 2.6, 6.0
SP_FL_D, SP_W, SP_BARREL_D, SP_BORE = 48.0, 32.0, 24.0, 10.0
SP_FELT, SP_WASH, SP_NUT, CHEEK_T = 2.0, 1.6, 6.5, 5.0

# ---------------- Rev 3 geometry decisions ----------------
D_CUT = 82.0                     # max part depth in Y (see MANIFEST proof)
FRONT_BAR_T = 16.0               # front clamp bar depth (Y)
PART_EDGE = 17.5                 # part front edge behind front-bar front face
YT_MIN = 56.0                    # table front face limit (tank front wall inner ~54.4-55.2)
YW = YT_MIN + PART_EDGE + D_CUT  # 155.5  fixed cutting-wire Y
YT_MAX = YW - PART_EDGE          # 138.0
YT_NOM = 0.5 * (YT_MIN + YT_MAX) # 97.0
SIDE_BAR_L = 96.0
Y_BRG_F = YW + R_WIRE_BRG        # 166.5
Y_PUL_R = Y_RET - R_WIRE_PUL     # 231.2
LZ0, LZ1 = 33.0, 41.0            # table ledge
XW_MIN, XW_MAX = 70.0, 240.0     # wire travel (verified by audit)
NOZ_TIP_Z = 95.0
LEDGE_Z = NOZ_TIP_Z + TIP_L
GUIDE_TIP_Z = 140.0
G_LEDGE_Z = GUIDE_TIP_Z + TIP_L
PL_Z0, PL_Z1 = 161.0, 167.0      # saddle plate on the X car
H_Y0, H_Y1 = 252.0, 260.0        # hanger plate
H_Z0, H_Z1 = 104.0, 212.0
ARM_Z0, ARM_Z1 = 188.0, 212.0
ARM_Y0 = YW - 40.0               # 115.5
SP_Y, SP_Z = YW - 18.0, ARM_Z0 - 38.0
YOKE_X0 = -(SP_W/2 + SP_FELT + SP_WASH + 0.15)
YOKE_X1 = SP_W/2 + SP_WASH + SP_FELT + SP_NUT + 0.15
YOKE_Y0, YOKE_Y1 = YW - 38.35, YW - 3.35
TK_Y, TK_Z, TK_R = Y_RET - 14.0, 150.0, 14.0
