"""Complete Rev 2 Wire EDM 3D assembly scene using ALL actual exported STLs + hardware.
Global frame: X right, Y rear, Z up (mm). Frame bar bottoms at Z=0, bench at Z=-5.
"""
import json
import numpy as np
import trimesh
from manifold3d import Manifold, Mesh

STL_R1 = "project files"
STL_R2 = "project files"
RIMS   = "project files"

with open(STL_R2 + "build_summary.json") as f:
    SUMMARY = {r["file"]: r for r in json.load(f)}

def Rz(deg):
    c, s = np.cos(np.radians(deg)), np.sin(np.radians(deg))
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])

def mat(cols):
    return np.array(cols, float).T

def tom(tm):
    return Manifold(Mesh(
        vert_properties=np.asarray(tm.vertices, dtype=np.float32),
        tri_verts=np.asarray(tm.faces, dtype=np.uint32),
    ))

def fromm(M):
    me = M.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)

_cache = {}
def load_stl(path):
    if path not in _cache:
        _cache[path] = trimesh.load(path)
    return _cache[path].copy()

def unprint(fname, A, b):
    """Load exported Rev 2 STL and map from print frame back to exact engineering frame."""
    tm = load_stl(STL_R2 + fname)
    shift = np.array(SUMMARY[fname]["drop_shift"], float)
    A = np.array(A, float)
    b = np.array(b, float)
    T = np.eye(4)
    T[:3, :3] = A.T
    T[:3, 3] = A.T @ (shift - b)
    tm.apply_transform(T)
    return tm

def place(tm, R=None, t=(0, 0, 0), pre=(0, 0, 0)):
    m = tm.copy()
    T = np.eye(4)
    if R is not None:
        T[:3, :3] = R
    T[:3, 3] = np.asarray(t, float) - (T[:3, :3] @ np.asarray(pre, float))
    m.apply_transform(T)
    return m

def box(x0, x1, y0, y1, z0, z1):
    m = trimesh.creation.box([x1 - x0, y1 - y0, z1 - z0])
    m.apply_translation([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2])
    return m

def cyl(d, p0, p1, sections=48):
    p0 = np.asarray(p0, float); p1 = np.asarray(p1, float)
    return trimesh.creation.cylinder(radius=d / 2, segment=[p0, p1], sections=sections)

COL = dict(
    bar="#aab4be", plate="#1f77b4", print_="#e8590c", rail="#495057", carr="#2f9e44",
    motor="#212529", hw="#868e96", tank="#74c0fc", box_p="#c86b28", box_l="#2b6cb0",
    wire="#f59f00", wire_ret="#e03131", blank="#adb5bd", rim="#9775fa", leg="#d9480f",
)

class Item:
    def __init__(self, name, tm, kind, color, label=None, stl=None):
        self.name, self.tm, self.kind, self.color, self.label, self.stl = name, tm, kind, color, label or name, stl
        self._m = None
    @property
    def man(self):
        if self._m is None:
            self._m = tom(self.tm)
        return self._m
    @property
    def bounds(self):
        return self.tm.bounds

P = dict(
    xt=165.0, yt=152.0,     # tank center
    xc=165.0,               # wire column & cutting wire X
    yw=195.0,               # cutting wire Y (front tangent of 608-2RS)
    c_y=100.0,              # nominal Y carriage center (beam Y center)
    c_x=165.0,              # nominal X carriage center
    blank_d=40.0,           # test gear blank diameter (mm)
    blank_h=6.0,            # test gear blank thickness (mm)
)

BAR_TOP = 20.0
CAR_TOP = BAR_TOP + 13.0    # 33.0
SHAFT_Z = BAR_TOP + 25.0    # 45.0
BENCH   = -5.0
BX0, BX1 = 15.0, 315.0      # X-beam 300 mm uncut
ZB0, ZB1 = 128.0, 148.0     # X-beam Z

def build(**kw):
    p = dict(P); p.update(kw)
    S = {}
    def add(name, tm, kind, color, label=None, stl=None):
        S[name] = Item(name, tm, kind, color, label, stl)

    xc, xt, yt, yw, c_y, c_x = p["xc"], p["xt"], p["yt"], p["yw"], p["c_y"], p["c_x"]

    # ---------------- 1. Base Frame (4 uncut 300 mm 2020 bars + 4 bottom corner plates) ----------------
    add("bar_L",  box(0, 20, 0, 300, 0, 20),     "bar", COL["bar"], "2020 L (Y rail) 300")
    add("bar_R",  box(320, 340, 0, 300, 0, 20),  "bar", COL["bar"], "2020 R (roller rail) 300")
    add("bar_F",  box(20, 320, 0, 20, 0, 20),    "bar", COL["bar"], "2020 F 300")
    add("bar_Rr", box(20, 320, 280, 300, 0, 20), "bar", COL["bar"], "2020 Rear 300")
    for nm, (rot, tx, ty) in dict(FL=(0, 0, 0), FR=(90, 340, 0), RR=(180, 340, 300), RL=(270, 0, 300)).items():
        add("plate01_" + nm, place(load_stl(STL_R1 + "01_2020_corner_plate_x8.stl"), Rz(rot), (tx, ty, -5.0)),
            "plate", COL["plate"], "01 corner plate " + nm, "01")

    # ---------------- 2. Acrylic Tank + the print coordinator's Top Rim & Bottom Cradle ----------------
    zb = BENCH + 2.4; H = 103.0; zt = zb + H
    def rect_pts(wx, wy, z):
        return [[sx * wx / 2, sy * wy / 2, z] for sx in (-1, 1) for sy in (-1, 1)]
    outer = trimesh.convex.convex_hull(np.array(rect_pts(250.8, 201.6, zb) + rect_pts(252.41, 200.03, zt)))
    t = 3.175
    inner = trimesh.convex.convex_hull(np.array(rect_pts(250.8 - 2*t, 201.6 - 2*t, zb + t) + rect_pts(252.41 - 2*t, 200.03 - 2*t, zt + 1)))
    shell = fromm(tom(outer) - tom(inner)); shell.apply_translation([xt, yt, 0])
    add("tank", shell, "tank", COL["tank"], "Acrylic tank 252.4x200x103")
    rim = load_stl(RIMS + "edm_tank_top_rim_installed_orientation.stl"); rim.apply_translation([xt, yt, zt])
    add("tank_rim", rim, "tank", COL["rim"], "the print coordinator top rim")
    cr = load_stl(RIMS + "edm_tank_bottom_cradle.stl"); cr.apply_translation([xt, yt, BENCH])
    add("tank_cradle", cr, "tank", COL["rim"], "the print coordinator bottom cradle")

    # ---------------- 3. Y Axis on bar_L (UNCUT 300 mm MGN12H rail!) ----------------
    xL = 10.0
    add("railY", box(xL - 6, xL + 6, 0, 300, BAR_TOP, BAR_TOP + 8), "rail", COL["rail"], "MGN12H rail 300 uncut (Y)")
    add("carY",  box(xL - 13.5, xL + 13.5, c_y - 22.7, c_y + 22.7, BAR_TOP + 3, CAR_TOP), "carr", COL["carr"], "MGN12H car (Y)")

    # 03_Y and 04_Y: bar-local (u,v,w) -> global via Rz(90) + translate (xL, 0, 0)
    m03_eng = unprint("03_nema17_end_mount_x2.stl", [[0,1,0],[0,0,1],[1,0,0]], [0,0,12])
    m04_eng = unprint("04_608zz_end_block_x2.stl",  [[0,-1,0],[0,0,1],[-1,0,0]], [0,0,313])
    add("p03_Y", place(m03_eng, Rz(90), (xL, 0, 0)), "print", COL["print_"], "03 NEMA17 side mount (Y)", "03")
    add("p04_Y", place(m04_eng, Rz(90), (xL, 0, 0)), "print", COL["print_"], "04 608ZZ side block (Y)", "04")

    # 05 Y-riser with integrated nut pocket
    m05_eng = unprint("05_y_riser_integrated_nut_x1.stl", [[1,0,0],[0,0,1],[0,-1,0]], [0,0,19])
    add("p05", place(m05_eng, None, (0, c_y, 0)), "print", COL["print_"], "05 Y-riser + integrated nut", "05")

    add("motY",   box(xL - 21.15, xL + 21.15, -52, -12, SHAFT_Z - 21.15, SHAFT_Z + 21.15), "motor", COL["motor"], "NEMA17 (Y)")
    add("shaftY", cyl(5,  (xL, -12, SHAFT_Z), (xL, 12, SHAFT_Z)), "hw", COL["hw"], "motor shaft (Y)")
    add("coupY",  cyl(19, (xL, -2, SHAFT_Z),  (xL, 23, SHAFT_Z)), "hw", COL["hw"], "5-8 coupler (Y)")
    add("screwY", cyl(8,  (xL, 13, SHAFT_Z),  (xL, 313, SHAFT_Z)), "hw", COL["hw"], "Tr8x2 300 (Y)")
    add("brgY",   cyl(22, (xL, 302.5, SHAFT_Z), (xL, 309.5, SHAFT_Z)), "hw", COL["hw"], "608ZZ (Y)")

    # ---------------- 4. X Beam (300 mm uncut) + Right Roller Leg (06) + X Axis ----------------
    add("beam",  box(BX0, BX1, c_y - 10, c_y + 10, ZB0, ZB1), "bar", COL["bar"], "2020 X beam 300")
    add("railX", box(BX0, BX1, c_y - 6, c_y + 6, ZB1, ZB1 + 8), "rail", COL["rail"], "MGN12H rail 300 uncut (X)")
    add("carX",  box(c_x - 22.7, c_x + 22.7, c_y - 13.5, c_y + 13.5, ZB1 + 3, ZB1 + 13), "carr", COL["carr"], "MGN12H car (X)")

    add("p03_X", place(m03_eng, None, (BX0, c_y, ZB0)), "print", COL["print_"], "03 NEMA17 side mount (X)", "03")
    add("p04_X", place(m04_eng, None, (BX0, c_y, ZB0)), "print", COL["print_"], "04 608ZZ side block (X)", "04")

    # 06 Right-side X-beam roller leg + 608-ZZ bearing rolling on bar_R (Z=20.0)
    m06_eng = unprint("06_x_beam_right_roller_leg_x1.stl", [[1,0,0],[0,-1,0],[0,0,-1]], [0,0,128])
    add("p06", place(m06_eng, None, (0, c_y, 0)), "print", COL["leg"], "06 right roller leg", "06")
    add("brg_leg", cyl(22, (326.5, c_y, 31.0), (333.5, c_y, 31.0)), "hw", COL["hw"], "608ZZ roller (right leg)")

    # 07 X workpiece dipper arm with integrated nut pocket
    m07_eng = unprint("07_x_workpiece_dipper_arm_x1.stl", [[0,-1,0],[0,0,1],[-1,0,0]], [0,0,18])
    add("p07", place(m07_eng, None, (c_x, c_y, 0)), "print", COL["print_"], "07 workpiece dipper arm", "07")

    zs = ZB1 + 25.0  # 173.0
    add("motX",   box(BX0 - 52, BX0 - 12, c_y - 21.15, c_y + 21.15, zs - 21.15, zs + 21.15), "motor", COL["motor"], "NEMA17 (X)")
    add("shaftX", cyl(5,  (BX0 - 12, c_y, zs), (BX0 + 12, c_y, zs)), "hw", COL["hw"], "motor shaft (X)")
    add("coupX",  cyl(19, (BX0 - 2, c_y, zs),  (BX0 + 23, c_y, zs)), "hw", COL["hw"], "5-8 coupler (X)")
    add("screwX", cyl(8,  (BX0 + 13, c_y, zs), (BX0 + 313, c_y, zs)), "hw", COL["hw"], "Tr8x2 300 (X)")
    add("brgX",   cyl(22, (BX0 + 302.5, c_y, zs), (BX0 + 309.5, c_y, zs)), "hw", COL["hw"], "608ZZ (X)")

    # Steel gear blank clamped on 07's shelf (shelf Z=56..64, rear edge Y=c_y+72; blank rests on Z=64..64+h, centered at Y=c_y+72)
    bd, bh = p["blank_d"], p["blank_h"]
    add("blank", cyl(bd, (c_x, c_y + 72.0, 64.0), (c_x, c_y + 72.0, 64.0 + bh), 64), "blank", COL["blank"], f"steel blank O{bd:.0f}x{bh:.0f}")

    # ---------------- 5. Wire Column + Upper Arm (2 uncut 300 mm bars + 2 upper corner plates) ----------------
    add("col",    box(xc - 10, xc + 10, 280, 300, BAR_TOP, BAR_TOP + 300), "bar", COL["bar"], "2020 wire column 300")
    add("arm_up", box(xc - 10, xc + 10, -20, 280, 300, 320),               "bar", COL["bar"], "2020 upper arm 300")
    RLu_R = mat([(0, -1, 0), (0, 0, -1), ( 1, 0, 0)])
    RLu_L = mat([(0, -1, 0), (0, 0, -1), (-1, 0, 0)])
    add("plate01_up_R", place(load_stl(STL_R1 + "01_2020_corner_plate_x8.stl"), RLu_R, (xc + 10, 300, 320)), "plate", COL["plate"], "01 corner plate (upper +X)", "01")
    add("plate01_up_L", place(load_stl(STL_R1 + "01_2020_corner_plate_x8.stl"), RLu_L, (xc - 10, 300, 320)), "plate", COL["plate"], "01 corner plate (upper -X)", "01")

    # 08 Dead-plumb upper MK8 nozzle holder (X=xc, Y=yw=195, Z=95..300)
    m08_eng = unprint("08_upper_mk8_nozzle_holder_x1.stl", [[0,1,0],[0,0,1],[1,0,0]], [0,0,10])
    add("p08", place(m08_eng, None, (xc, 0, 0)), "print", COL["print_"], "08 upper MK8 holder (plumb)", "08")

    # 09 Submerged J-arm ceramic bearing guide (hooks over tank rim, ZERO holes in tank!)
    m09_eng = unprint("09_lower_j_arm_ceramic_guide_x1.stl", [[1,0,0],[0,-1,0],[0,0,-1]], [0,0,124])
    add("p09", place(m09_eng, None, (xc, 0, 0)), "print", COL["print_"], "09 submerged J-arm guide", "09")

    # SINGLE 608-2RS ceramic bearing (Ø22x7) at (xc, yw+11=206, Z=28)
    zp = 28.0
    add("pulley_ceramic", cyl(22, (xc - 3.5, yw + 11.0, zp), (xc + 3.5, yw + 11.0, zp)), "hw", "#e9ecef", "608-2RS ceramic bearing (single)")

    # Cutting wire (front tangent, 0.0 deg plumb, X=xc, Y=yw=195, Z=28..95) + 180-deg return wire leg (rear tangent, X=xc, Y=yw+22=217, Z=28..300)
    add("wire_cut", cyl(0.8, (xc, yw, zp),        (xc, yw, 95.0),  16), "wire", COL["wire"],     "cutting wire (0.0 deg plumb)")
    add("wire_ret", cyl(0.8, (xc, yw + 22.0, zp), (xc, yw + 22.0, 300.0), 16), "wire", COL["wire_ret"], "return wire leg (+22 mm)")

    # 10 Worm motor mount on -X face of col at Z=205..250 (clears plate01_up_L Z=260..320 by 10 mm)
    Rw = mat([(0, 1, 0), (0, 0, -1), (-1, 0, 0)])
    add("p10", place(load_stl(STL_R2 + "10_worm_motor_2020_mount_x1.stl"), Rw, (xc - 10, 290 - 6.5, 250)), "print", COL["print_"], "10 worm motor mount", "10")

    # ---------------- 6. Zero-Cantilever Rear-Column Electronics Housings (11-14) ----------------
    # Print frame -> global on rear face Y=300: local (x, y, z) -> global (xc + x, 300 + z, z_center + y)
    # Check det: x' = x, y' = z, z' = y -> det = -1! WAIT: fix!
    # We want local Z (box depth) -> global +Y!
    # Use R_box: local x -> global +X, local y -> global +Z, local z -> global +Y? det = -1 (reflection).
    # Instead: local x -> global -X, local y -> global +Z, local z -> global +Y -> det = +1!!
    # Let's check: (-1,0,0) x (0,0,1) = (0,1,0) -> +Y! YES! det = +1!
    R_box = mat([(-1, 0, 0), (0, 0, 1), (0, 1, 0)])
    R_lid = mat([(1, 0, 0), (0, 0, 1), (0, -1, 0)])  # flipped lid facing -Y onto box

    # 13 Logic Board Structural T-Joint Box (global Z=0..77.6, center Z=48.8, backplate flush on Y=300!)
    m13 = unprint("13_logic_board_tjoint_box_base_x1.stl", np.eye(3), [0, 0, 0])
    m14 = unprint("14_logic_board_tjoint_box_lid_x1.stl",  np.eye(3), [0, 0, 0])
    add("p13", place(m13, R_box, (xc, 300.0, 48.8)), "print", COL["box_l"], "13 logic T-joint box base", "13")
    add("p14", place(m14, R_lid, (xc, 300.0 + 33.0 + 3.0, 48.8)), "print", COL["box_l"], "14 logic T-joint box lid", "14")

    # 11 Power Board Vertical-Column Box (global Z=120..177.6, center Z=148.8, backplate flush on Y=300!)
    m11 = unprint("11_power_board_vertical_box_base_x1.stl", np.eye(3), [0, 0, 0])
    m12 = unprint("12_power_board_vertical_box_lid_x1.stl",  np.eye(3), [0, 0, 0])
    add("p11", place(m11, R_box, (xc, 300.0, 148.8)), "print", COL["box_p"], "11 power vertical box base", "11")
    add("p12", place(m12, R_lid, (xc, 300.0 + 47.0 + 3.0, 148.8)), "print", COL["box_p"], "12 power vertical box lid", "12")

    return S, p
