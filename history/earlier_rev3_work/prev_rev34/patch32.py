
import re
P = "project files"
# ---------- r3_lib ----------
lib = open(P + "r3_lib.py").read()
if "Rev 3.2" not in lib:
    lib += '''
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
SHELF = dict(x0=262.0, x1=298.0, y0=306.0, y1=445.0, z0=158.0, z1=164.0)
SPOOL = dict(xs=289.0, y=428.0, z=198.0, r_mid=18.0)   # stationary spool axle (along X); wire leaves the bottom tangent at mid-layer radius -> Z 180
CRADLE = dict(x0=262.0, x1=322.0, y0=410.0, y1=446.0, z0=164.0, z1=169.0)
'''
    open(P + "r3_lib.py", "w").write(lib)
# ---------- build_rev3 ----------
b = open(P + "build_rev3.py").read()
def cut(src, start, end):
    i = src.index(start); j = src.index(end, i); return src[:i] + src[j:]
b = cut(b, "# ================= 01 beam post", "# ================= 04y")
b = cut(b, "def build_08b():", "def nozzle_boss")
# build_08: hanger wire hole + F2 pilot
b = b.replace("""    for z in (126.0, 146.0):
        m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, XC, z)                     # J-arm flange pilots""", """    for z in (126.0, 146.0):
        m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, XC, z)                     # J-arm flange pilots
    m -= cyl_y(4.2, H_Y0 - 1, H_Y1 + 1, XC, Z_RUN)                      # Rev 3.2: supply wire passes through the hanger plate
    m -= cyl_z(M3T, PL_Z1 - 5, PL_Z1 + 0.5, XC + F2_DX, F2_Y)           # Rev 3.2: F2 pulley stand-off pilot (heat-set insert)""")
# build_08d pilots
b = b.replace("""    for y in (YOKE_Y0 + 7.0, YOKE_Y1 - 8.0):
        m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, XC, y)                 # spool yoke pilots
    for y in (YW + 3.5, YW + 27.5):
        m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, XC, y)                 # nozzle holder pilots""", """    for y in NH_Y:
        m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, XC, y)                 # nozzle holder pilots""")
# build_08c
i = b.index("def build_08c():"); j = b.index("# ================= 09 lower")
new08c = '''def build_08c():
    """Rev 3.2: nozzle holder with F3 fork (horizontal-axis 623 pulley above the guide) and a 4 mm wire tunnel along Y"""
    s0, s1 = YW + 10.0, YW + 20.0
    py0 = YW + 11.5                                                     # plate front (181.5), clears F3 (Y 170..180)
    top = box(XC - 10, XC + 10, py0, YW + 34.5, ARM_Z0 - 8.0, ARM_Z0)
    stem = box(XC - 10, XC + 10, s0, s1, LEDGE_Z - 3.0, ARM_Z0)
    stem -= box(XC - 11, XC + 11, s0 - 1, py0, F3_Z - 9.0, ARM_Z0 + 1)  # notch the stem front above Z 166
    fork = box(XC - 10, XC + 10, YW - 2.0, py0 + 0.5, F3_Z - 9.0, ARM_Z0)
    fork -= box(XC - 2.4, XC + 2.4, YW - 3.0, py0 - 0.01, F3_Z - 10.0, ARM_Z0 + 1)   # pulley slot, open to the bottom and front
    fork -= cyl_x(M3, XC - 11, XC + 11, F3_Y, F3_Z)                     # F3 axle
    m = top + stem + fork + nozzle_boss(LEDGE_Z, YW - 6.0, s1) + nozzle_boss(G_LEDGE_Z, YW - 6.0, s1)
    for z0, z1 in ((104, 134), (150, 176)):
        m -= box(XC - 11, XC + 11, s0 + 3.0, s1 - 3.0, z0, z1)
    m -= box(XC - 2.0, XC + 2.0, YW - 3.0, YW + 36.0, Z_RUN - 2.0, Z_RUN + 2.0)      # wire tunnel (open groove under the plate, closed tunnel in the stem)
    for y in NH_Y:
        m -= cyl_z(M3, ARM_Z0 - 9, ARM_Z0 + 1, XC, y)
    return m

'''
b = b[:i] + new08c + b[j:]
# new builders before export section
newb = '''
# ================= Rev 3.2: rear gussets (replace strips), spool shelf, spool cradle =================
def build_gusset(side):
    """Gamma gusset, 10 thick (Y 340..350): bar over the beam rear + leg down the column + 30 mm web. Boxes bolt to the bar; prints flat."""
    g = GUS[side]; x0, x1 = g["bar"]; cx = g["cx"]
    y0, y1 = YB + 10, YB + 20
    m = box(x0, x1, y0, y1, 128, 148) + box(cx - 20, cx + 20, y0, y1, 0, 128)
    s = 1 if side == "L" else -1
    edge = cx + 20 * s
    m += prism_xz([(edge, 128.0), (edge + 30 * s, 128.0), (edge, 98.0)], y0, y1)
    for xx in (x0 + 10, x1 - 10):
        m -= cyl_y(M5, y0 - 1, y1 + 1, xx, 138)                       # beam rear T-slot
    for xx in (x0 + 25, x1 - 25):
        m -= cyl_y(M5, y0 - 1, y1 + 1, xx, 138)                       # enclosure backplate
    for z in (40.0, 70.0, 100.0):
        m -= cyl_y(M5, y0 - 1, y1 + 1, cx, z)                         # column rear T-slot
    for xx in (cx - 14.0, cx + 14.0):
        m -= cyl_y(M5, y0 - 1, y1 + 1, xx, 10)                        # bar_Rr rear T-slot
    return m

def build_17():
    """Stationary spool shelf: front plate on the beam front T-slot (M5 x2), shelf over the beam, hollow triangular web behind it. YZ profile extruded 36 in X."""
    s = SHELF; X0, X1 = s["x0"], s["x1"]
    m = prism_yz([(s["y0"], s["z0"]), (s["y1"], s["z0"]), (s["y1"], s["z1"]), (s["y0"], s["z1"])], X0, X1)
    m += prism_yz([(315.0, 128.0), (320.0, 128.0), (320.0, s["z0"] + 0.01), (315.0, s["z0"] + 0.01)], X0, X1)
    tri = [(352.0, s["z0"] + 0.01), (352.0, 128.0), (s["y1"], s["z0"] + 0.01)]
    t = 6.0
    # inner triangle = outer offset inward by t (computed with shapely)
    import shapely.geometry as sg
    inner = list(sg.Polygon(tri).buffer(-t, join_style=2).exterior.coords)[:-1]
    m += prism_yz(tri, X0, X1) - prism_yz(inner, X0 - 1, X1 + 1)
    for xx in (270.0, 290.0):
        m -= cyl_y(M5, 314.0, 321.0, xx, 138)                          # to beam front T-slot
        m -= cyl_z(M3T, s["z1"] - 5, s["z1"] + 1, xx, 421.0)           # cradle screws
        m -= cyl_z(M3T, s["z1"] - 5, s["z1"] + 1, xx, 438.0)
    m -= cyl_z(M3T, s["z1"] - 5, s["z1"] + 1, F1[0], F1[1])           # F1 stand-off pilot (heat-set insert)
    return m

def build_17b():
    """Spool cradle: base plate + 2 cheeks (46 mm between), M8 axle along X at (Y 428, Z 198). Prints flat."""
    c = CRADLE; xs = SPOOL["xs"]; ys, zs = SPOOL["y"], SPOOL["z"]
    m = box(c["x0"], c["x1"], c["y0"], c["y1"], c["z0"], c["z1"])
    for xa, xb in ((xs + YOKE_X0 - CHEEK_T, xs + YOKE_X0), (xs + YOKE_X1, xs + YOKE_X1 + CHEEK_T)):
        ch = prism_yz([(c["y0"], c["z1"]), (c["y1"], c["z1"]), (ys + 13, zs + 6), (ys - 13, zs + 6)], xa, xb) + cyl_x(26.0, xa, xb, ys, zs)
        m += ch
    m -= cyl_x(M8, xs + YOKE_X0 - CHEEK_T - 1, xs + YOKE_X1 + CHEEK_T + 1, ys, zs)
    for xx in (270.0, 290.0):
        for yy in (421.0, 438.0):
            m -= cyl_z(M3, c["z0"] - 1, c["z1"] + 1, xx, yy)
    return m

'''
b = b.replace("# ================= export =", newb + "# ================= export =", 1)
# PARTS
i = b.index("PARTS = ["); j = b.index("def _orient")
parts = b[i:j]
parts = parts.replace('    ("r3_01_beam_post_x2.stl",                       lambda: build_post("L"), "yfront", 2),\n', '')
parts = re.sub(r'    \("r3_02a_rear_standoff[^\n]*\n', '    ("r3_02a_rear_gusset_left_x1.stl",              lambda: build_gusset("L"), "yfront", 1),\n', parts)
parts = re.sub(r'    \("r3_02b_rear_standoff[^\n]*\n', '    ("r3_02b_rear_gusset_right_x1.stl",             lambda: build_gusset("R"), "yfront", 1),\n', parts)
parts = re.sub(r'    \("r3_08b_supply[^\n]*\n', '', parts)
parts = parts.replace('    ("r3_09b_rear_abs_pulley_x2.stl",', '    ("r3_17_spool_shelf_bracket_x1.stl",            build_17, "xface", 1),\n    ("r3_17b_spool_cradle_x1.stl",                  build_17b, "flat", 1),\n    ("r3_09b_rear_abs_pulley_x2.stl",')
b = b[:i] + parts + b[j:]
open(P + "build_rev3.py", "w").write(b)
print("ok")
