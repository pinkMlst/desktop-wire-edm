"""Rev 2 wire-feed assembly (08, 08b, 09, 09b, 09d) in GLOBAL engineering frame (X right, Y rear, Z up, mm).
Wire plane: X = XC.  Every STL is exported in a support-free print orientation; build_* return engineering-frame Manifolds.
"""
import sys, json, math
sys.path.insert(0, "project files")
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection
from wf_helpers import box, cyl_z, cyl_x, cyl_y, M3, M8, SEG
from wf_helpers import prism_yz as _prism_yz
def prism_yz(pts, x0, x1):
    a = sum(pts[i][0]*pts[(i+1)%len(pts)][1] - pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))
    if a < 0: pts = list(reversed(pts))
    return _prism_yz(pts, x0, x1)

OUT = "project files"
XC = 165.0                      # wire plane / wire column / upper arm centre X

# ---------------- Rev 2 facts read from scene_rev2.py / tank STL sections (not assumed) ----------------
YW = 195.0                      # cutting wire Y (Rev 2 value)
TANK_IN_FLOOR_Z = 0.575         # tank inner floor
TANK_TOP_Z = 100.4              # tank wall top
RIM_TOP_Z = 102.8               # the print coordinator's top rim top
RIM_LIP_Y = 246.5               # the print coordinator's rim inner lip front face (Z 87.7..102.8) at X=xc  -> J-arm must stay in front of this
RIM_OUT_Y = 254.9               # rim outer Y
ARM_UNDER_Z = 300.0             # upper 2020 arm underside
COL_FRONT_Y = 280.0             # wire column front face

# ---------------- Wire-feed design parameters ----------------
BRG_D, BRG_W = 22.0, 7.0        # 608-2RS ceramic / 608-ZZ
PUL_D, PUL_W, PUL_GROOVE = 22.0, 7.0, 1.0   # ABS pulley 09b, groove depth -> wire rides at R=10.0
R_WIRE_BRG = BRG_D / 2          # 11.0
R_WIRE_PUL = PUL_D / 2 - PUL_GROOVE  # 10.0
Z_BRG_F = 17.5                  # front ceramic bearing centre Z
Z_WIRE_LOW = Z_BRG_F - R_WIRE_BRG   # 6.5 horizontal return wire height
Y_BRG_F = YW + R_WIRE_BRG       # 206.0 (wire drops plumb on the FRONT tangent, Y=195)
Y_RET = 241.2                   # vertical spent-wire Y
Y_PUL_R = Y_RET - R_WIRE_PUL    # 231.2 rear pulley centre
Z_PUL_R = Z_WIRE_LOW + R_WIRE_PUL   # 16.5
STEM_Y0, STEM_Y1 = 243.0, 246.2  # stem hugs rear wall, 0.3 mm in front of rim lip (246.5)
J_Z0 = 1.5                      # J-arm bottom Z (0.9 mm above tank floor)
ARCH_Z0, ARCH_Z1 = 106.0, 120.0
FAIR_Z0 = ARCH_Z0

# MK8 nozzle (tip down, threads up). Nominal: tip 3.9, hex 7 AF x 3.0, thread M6x1 (5..8 mm, measure!)
HEX_AF, HEX_H, TIP_L = 7.0, 3.0, 3.9
POCKET_AF = 7.3
NOZ_TIP_Z = 95.0
LEDGE_Z = NOZ_TIP_Z + TIP_L     # 98.9
POCKET_D = 2.6                  # hex top 0.4 mm proud of boss top
BOSS_T = 5.6
BOSS_TOP = LEDGE_Z + POCKET_D   # 101.5
GUIDE_TIP_Z = 135.0
G_LEDGE_Z = GUIDE_TIP_Z + TIP_L
G_BOSS_TOP = G_LEDGE_Z + POCKET_D

# Supply spool (ASSUMED generic small spool: verify with calipers)
SP_FL_D, SP_W, SP_BARREL_D, SP_BORE = 48.0, 32.0, 24.0, 10.0
SP_Y, SP_Z = 213.0, 262.0
SP_FELT, SP_WASH, SP_NUT = 2.0, 1.6, 6.5
YOKE_X0 = -(SP_W/2 + SP_FELT + SP_WASH + 0.15)            # cheek A inner (local X)
YOKE_X1 = SP_W/2 + SP_WASH + SP_FELT + SP_NUT + 0.15      # cheek B inner
CHEEK_T = 5.0
YOKE_Y0, YOKE_Y1 = 195.0, 231.0
YOKE_PLATE_Z0 = 294.0

def hexprism_z(af, z0, z1, x=0.0, y=0.0):
    R = af / math.sqrt(3.0)
    pts = [(x + R*math.cos(math.radians(90+60*i)), y + R*math.sin(math.radians(90+60*i))) for i in range(6)]
    return Manifold.extrude(CrossSection([pts]), z1 - z0).translate([0, 0, z0])

def cone_z(r0, r1, z0, z1, x, y, seg=SEG):
    return Manifold.cylinder(z1 - z0, r0, r1, seg).translate([x, y, z0])

def nozzle_boss(m_boss_ledge, y0=176.0, y1=205.0):
    """Boss plate (local X) with Ø6.8 cone hole + hex pocket (flats perpendicular to X -> support-free horizontal)."""
    top = m_boss_ledge + POCKET_D
    b = box(-10, 10, y0, y1, m_boss_ledge - 3.0, top)
    b -= cyl_z(6.8, m_boss_ledge - 4, m_boss_ledge + 0.01, 0.0, YW)
    b -= hexprism_z(POCKET_AF, m_boss_ledge, top + 1, 0.0, YW)
    return b

# ============================ 08 ============================
def build_08():
    top = box(-10, 10, 142, 188, 292, 300)
    stem = box(-10, 10, 176, 186, LEDGE_Z - 3.0, 292)
    m = top + stem + nozzle_boss(LEDGE_Z) + nozzle_boss(G_LEDGE_Z)
    for z0 in (160, 205, 250):                       # lightening windows (through X, zero overhang)
        m -= box(-11, 11, 178, 182, z0, z0 + 36)
    for y in (150.0, 170.0):
        m -= cyl_z(M3, 291, 301, 0.0, y)
    return m

# ============================ 08b ============================
def build_08b():
    plate = box(YOKE_X0 - CHEEK_T, YOKE_X1 + CHEEK_T, YOKE_Y0, YOKE_Y1, YOKE_PLATE_Z0, ARCH_UNDER)
    cheeks = None
    for (xa, xb) in ((YOKE_X0 - CHEEK_T, YOKE_X0), (YOKE_X1, YOKE_X1 + CHEEK_T)):
        c = prism_yz([(YOKE_Y0, ARCH_UNDER), (YOKE_Y1, ARCH_UNDER), (SP_Y + 13, SP_Z + 6), (SP_Y - 13, SP_Z + 6)], xa, xb)
        c += cyl_x(26.0, xa, xb, SP_Y, SP_Z)
        cheeks = c if cheeks is None else cheeks + c
    m = plate + cheeks
    m -= cyl_x(M8, YOKE_X0 - CHEEK_T - 1, YOKE_X1 + CHEEK_T + 1, SP_Y, SP_Z)
    for y in (205.0, 225.0):
        m -= cyl_z(M3, YOKE_PLATE_Z0 - 1, ARCH_UNDER + 1, 0.0, y)
    return m
ARCH_UNDER = ARM_UNDER_Z

# ============================ 09 ============================
def build_09():
    plate = prism_yz([(206, J_Z0), (STEM_Y0, J_Z0), (STEM_Y0, 27.5), (206, 27.5)], -10.0, -5.3)
    plate += cyl_x(20.0, -10.0, -5.3, Y_BRG_F, Z_BRG_F)
    stem = box(-10, 10, STEM_Y0, STEM_Y1, J_Z0, ARCH_Z1)
    ribs = box(-10, -7.5, STEM_Y0 - 4, STEM_Y0, 20, 104) + box(7.5, 10, STEM_Y0 - 4, STEM_Y0, 28, 104)
    arch = box(-10, 10, STEM_Y0, COL_FRONT_Y, ARCH_Z0, ARCH_Z1)
    flange = box(-10, 10, 272, COL_FRONT_Y, 64, ARCH_Z1)
    gus = prism_yz([(272, 94), (260, ARCH_Z0), (272, ARCH_Z0)], -10, 10)
    # fairlead boss on arch front face (spent wire passes at Y_RET): hole + front-open slot + 45deg flares
    fair = box(-6, 6, STEM_Y0 - 5.2, STEM_Y0, FAIR_Z0, ARCH_Z1)
    m = plate + stem + ribs + arch + flange + gus + fair
    m -= cyl_z(3.0, FAIR_Z0 - 1, ARCH_Z1 + 1, 0.0, Y_RET)
    m -= box(-1.0, 1.0, STEM_Y0 - 6, Y_RET, FAIR_Z0 - 1, ARCH_Z1 + 1)
    m -= cone_z(3.5, 1.5, ARCH_Z1 - 2.0, ARCH_Z1 + 0.001, 0.0, Y_RET)
    m -= cone_z(1.5, 3.5, FAIR_Z0 - 0.001, FAIR_Z0 + 2.0, 0.0, Y_RET)
    m -= cyl_x(M8, -11, -5, Y_BRG_F, Z_BRG_F)
    m -= cyl_x(M8, -11, -5, Y_PUL_R, Z_PUL_R)
    for z in (78.0, 98.0):
        m -= cyl_y(M3, 271, COL_FRONT_Y + 1, 0.0, z)
    return m

# ============================ 09b / 09d (rotational, built on Z axis, bore on axis) ============================
def build_09b():
    """22 OD x 7 wide grooved ABS pulley, Ø8.4 bore, 45deg V-groove 1.0 deep (wire rides R=10.0)."""
    prof = [(4.2, 0), (11, 0), (11, PUL_W/2 - PUL_GROOVE - 0.5), (10.0, PUL_W/2 - 0.5 + 0.0)]
    # revolve profile (r, z): flat sides, 45deg groove down to R=10 at mid-plane
    zc = PUL_W / 2
    pts = [(4.2, 0), (11, 0), (11, zc - PUL_GROOVE), (10.0, zc), (11, zc + PUL_GROOVE), (11, PUL_W), (4.2, PUL_W)]
    return Manifold.revolve(CrossSection([pts]), SEG)

def build_09d():
    """Ø26 x 1.5 retainer flange for the front ceramic bearing + 0.3 mm inner-race spigot (Ø11)."""
    d = Manifold.cylinder(1.5, 13.0, 13.0, SEG) + Manifold.cylinder(0.3, 5.5, 5.5, SEG).translate([0, 0, 1.5])
    d -= Manifold.cylinder(3, 4.2, 4.2, SEG).translate([0, 0, -1])
    return d

# print orientations: 4x4 transforms engineering -> print (before drop-to-bed)
def T_side(xc_off=XC):      # (x_p,y_p,z_p) = (Y, Z, X+10)  [local X, -10 face on bed]
    return np.array([[0,1,0,0],[0,0,1,0],[1,0,0,10],[0,0,0,1]], float)
def T_upside(zref):         # (x_p,y_p,z_p) = (X, -Y, zref - Z)
    return np.array([[1,0,0,0],[0,-1,0,0],[0,0,-1,zref],[0,0,0,1]], float)

def to_tm(m):
    me = m.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)

def check_overhangs(tm):
    nz = tm.face_normals[:, 2]; zc = tm.triangles_center[:, 2]
    steep = (nz < -0.715) & (zc > 0.15); bad = []
    if steep.any():
        sub = tm.submesh([np.where(steep)[0]], append=True, only_watertight=False)
        for comp in sub.split(only_watertight=False):
            e = comp.bounds[1] - comp.bounds[0]
            if comp.area > 4.0 and min(e[0], e[1]) > 8.0:
                bad.append((round(float(comp.area), 1), [round(float(v), 1) for v in e], round(float(comp.bounds[0][2]), 1)))
    return bad

PARTS = [
    ("08_upper_mk8_nozzle_holder_x1.stl",       build_08,  "side",  1),
    ("08b_upper_supply_spool_holder_x1.stl",    build_08b, "upside", 1),
    ("09_lower_j_arm_ceramic_guide_x1.stl",     build_09,  "side",  1),
    ("09b_rear_abs_return_pulley_x1.stl",       build_09b, "axis",  2),
    ("09d_front_bearing_retainer_flange_x2.stl", build_09d, "axis",  2),
]

def eng_local(fn):
    """Engineering-frame manifold in LOCAL X (X-XC)."""
    return fn()

if __name__ == "__main__":
    summ = []
    for name, fn, orient, qty in PARTS:
        m = fn()
        tm = to_tm(m)
        eng_bounds = tm.bounds.copy()
        if orient == "side":
            T = T_side()
        elif orient == "upside":
            T = T_upside(ARM_UNDER_Z)
        else:
            T = np.eye(4)
        tm.apply_transform(T)
        b0 = tm.bounds[0].copy()
        tm.apply_translation(-b0)
        tm.export(OUT + name)
        bodies = len(tm.split(only_watertight=False)); ovh = check_overhangs(tm)
        ok = tm.is_watertight and tm.is_winding_consistent and bodies == 1 and abs(tm.bounds[0][2]) < 1e-4 and not ovh
        rec = dict(file=name, qty=qty, orient=orient, watertight=bool(tm.is_watertight), winding=bool(tm.is_winding_consistent), bodies=bodies,
                   extents=[round(float(v), 2) for v in tm.extents], vol_cm3=round(float(tm.volume/1000), 2),
                   est_abs_g=round(float(tm.volume/1000*1.04*0.55), 1), overhangs_gt8mm=ovh, ok=bool(ok),
                   eng_bounds_local=[[round(float(v), 2) for v in r] for r in eng_bounds])
        summ.append(rec)
        print("PASS" if ok else "FAIL", name, rec["extents"], rec["vol_cm3"], "cm3", "bodies", bodies, "wt", tm.is_watertight, "ovh", ovh)
    json.dump(summ, open(OUT + "wirefeed_summary.json", "w"), indent=2)
