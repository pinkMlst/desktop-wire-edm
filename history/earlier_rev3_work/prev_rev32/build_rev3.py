"""Rev 3 (portrait tank) printable parts (engineering frame, nominal pose) + export with support-free print orientations."""
import sys, json
sys.path.insert(0, "project files")
from r3_lib import *

# ================= 04y Y rear end block (Rev 2 04 block, trimmed for the butt-jointed bar_L) =================
def build_04y():
    sys.path.insert(0, "project files")
    import scene_rev2 as sr
    m04 = sr.unprint("04_608zz_end_block_x2.stl", [[0,-1,0],[0,0,1],[-1,0,0]], [0,0,313])
    p04 = from_tm(sr.place(m04, sr.Rz(90), (10.0, 0, 0)))
    p04 -= box(-0.01, 20.01, 20.0, 320.0, -1.0, 20.0)        # bar_L now runs through the old end plate
    p04 -= box(3.5, 16.5, 20.0, 320.0, 19.0, 28.6)           # clearance over the MGN12H rail (rail Z 20..28, X 4..16)
    return p04

# ================= 05 Y left carriage riser + bridge over the tank rim =================
CY0 = YT_NOM + 0.5 * SIDE_BAR_L   # carriage / hanger centre Y
def build_05():
    cy = CY0
    lx1 = TB_X0 + LEG_W
    m = box(-3.5, 30.5, cy - 24, cy + 24, 33, 39)
    m += box(22.5, 30.5, cy - 24, cy + 24, 33, 118)
    m += box(22.5, lx1, cy - 24, cy + 24, 106, 118)
    m += box(TB_X0, lx1, cy - 24, cy + 24, 41, 118)
    for xx in (0.0, 20.0):
        for dy in (-10.0, 10.0):
            m -= cyl_z(M3, 32, 40, xx, cy + dy)
    m -= box(-1.5, 21.5, cy - 7, cy - 3, 32, 40)              # clearance notch for the Tr8x2 flange
    for dy in (-16.0, 16.0):
        m -= cyl_z(M3T, 41, 54, TB_X0 + LEG_W / 2, cy + dy)   # leg bottom pilots (screw up through table ledge)
    return m

def build_05b():
    """Y Tr8x2 nut tower (L profile in Y-Z, 23 wide in X). Wall at Y cy-3..cy+3, foot behind it."""
    cy = CY0
    m = box(-1.5, 21.5, cy - 3, cy + 3, 39, 57) + box(-1.5, 21.5, cy + 3, cy + 15, 39, 43)
    m -= cyl_y(10.4, cy - 4, cy + 16, 10.0, 45.0)
    m = hole_pcd_y(m, cy - 4, cy + 4, 10.0, 45.0)
    for xx in (0.0, 20.0):
        m -= cyl_z(M3, 38, 44, xx, cy + 9)
    return m

# ================= 06 Y right roller yoke + riser + bridge (608-ZZ rollers on bar_R, centre X 290) =================
XR = 290.0
def build_06():
    cy = CY0
    o = XR - 330.0                                            # Rev 2/3L yoke was built around bar_R centre X 330
    rl0 = TB_X1 - LEG_W
    m = box(299.5 + o, 347.2 + o, cy - 30, cy + 30, 43, 49)
    m += box(312.8 + o, 319.4 + o, cy - 30, cy + 30, 8, 49)
    m += box(340.6 + o, 347.2 + o, cy - 30, cy + 30, 8, 49)
    m += box(299.5 + o, 307.5 + o, cy - 30, cy + 30, 43, 118)
    m += box(rl0, 307.5 + o, cy - 30, cy + 30, 106, 118)
    m += box(rl0, TB_X1, cy - 30, cy + 30, 41, 118)
    for dy in (-20.0, 20.0):
        m -= cyl_x(M8, 311 + o, 349 + o, cy + dy, 31.0)
    for dy in (-16.0, 16.0):
        m -= cyl_z(M3T, 41, 54, TB_X1 - LEG_W / 2, cy + dy)
    return m

# ================= 07 stationary 3-sided U table =================
def tslot_y(m, xc, y0, y1):
    m -= box(xc - 3.0, xc + 3.0, y0, y1, LZ0 - 1, LZ0 + 3.4)  # 6 wide nut channel (bottom)
    m -= box(xc - 1.7, xc + 1.7, y0, y1, LZ0 + 3.3, LZ1 + 1)  # 3.4 slot (top)
    return m
def tslot_x(m, yc, x0, x1):
    m -= box(x0, x1, yc - 3.0, yc + 3.0, LZ0 - 1, LZ0 + 3.4)
    m -= box(x0, x1, yc - 1.7, yc + 1.7, LZ0 + 3.3, LZ1 + 1)
    return m
SIDE_SLOT_X = (TB_X0 + LEG_W + 4.5, TB_X1 - LEG_W - 4.5)      # side T-slot centres (inboard of the leg screws)
FRONT_SLOTS = ((61.0, 102.5), (106.5, 148.0), (152.0, 193.5), (197.5, 239.0))
def build_07():
    yt = YT_NOM
    m = box(TB_X0, TB_X0 + BAR_W, yt, yt + SIDE_BAR_L, LZ0, LZ1) + box(TB_X1 - BAR_W, TB_X1, yt, yt + SIDE_BAR_L, LZ0, LZ1)
    m += box(TB_X0, TB_X1, yt, yt + FRONT_BAR_T, LZ0, LZ1)
    for xc in SIDE_SLOT_X:
        m = tslot_y(m, xc, yt + 22, yt + 46)
        m = tslot_y(m, xc, yt + 50, yt + 74)
    for x0, x1 in FRONT_SLOTS:
        m = tslot_x(m, yt + 7.0, x0, x1)
    cb = lambda m_, x, y: m_ - cyl_z(M3, LZ0 - 1, LZ1 + 1, x, y) - cyl_z(6.5, LZ0 - 1, LZ0 + 2.0, x, y)
    for dy in (-16.0, 16.0):
        m = cb(m, TB_X0 + LEG_W / 2, CY0 + dy + (yt - YT_NOM))
        m = cb(m, TB_X1 - LEG_W / 2, CY0 + dy + (yt - YT_NOM))
    return m

def build_07b():
    """strap clamp, local frame: heel y=0 (jack screw), toe y=24 (rests on part top), bottom z=0"""
    h = CL_W / 2
    m = box(-h, h, 0, 24, 0, 6)
    m -= box(-1.7, 1.7, 5.0, 10.0, -1, 7)                     # M3 slot (screw at y=7.5 -> front T-slot row)
    m -= cyl_z(M3T, -1, 7, 0.0, 1.5)                          # M3 heel jack screw (tapped)
    m -= box(-h + 1, h - 1, 19.5, 24.0, -1, 0.35)             # 0.25 mm stainless shim pocket under the toe (+ contact)
    return m

CB_X0, CB_X1 = SIDE_SLOT_X[0] - 3.0, SIDE_SLOT_X[1] + 3.0     # crossbar X extent (3 mm beyond the screws)
def build_07c():
    """crossbar, local frame: X CB_X0..CB_X1, Y 0..20, Z 0..8"""
    m = box(CB_X0, CB_X1, 0, 20, 0, 8)
    for x0, x1 in ((76, 118), (122, 178), (182, 224)):
        m -= box(x0, x1, 7.0, 13.0, -1, 3.4)
        m -= box(x0, x1, 8.3, 11.7, 3.3, 9)
    for xx in SIDE_SLOT_X:
        m -= cyl_z(M3, -1, 9, xx, 10.0)
        m -= cyl_z(6.5, 5.0, 9, xx, 10.0)
    return m

# ================= 08 moving C-frame saddle (carriage plate + hanger plate + skirts) =================
def build_08():
    x0, x1 = XC - 24, XC + 24
    m = box(x0, x1, H_Y0, YB + 19, PL_Z0, PL_Z1)                       # saddle plate over the MGN12H block
    m += box(x0, x1, YB - 19, YB - 14, 149.5, PL_Z0) + box(XC - 16, XC + 16, YB + 14, YB + 19, 149.5, PL_Z0)  # wrap-around skirts (0.5 mm from block)
    m += box(x0, x1, H_Y0, H_Y1, H_Z0, H_Z1)                            # hanger plate (J-arm + upper arm bolt to its front)
    m += prism_yz([(H_Y1, 150.0), (YB - 15, PL_Z0), (H_Y1, PL_Z0)], x0, x1)   # 45deg gusset hanger -> plate
    for xx in (XC - 10, XC + 10):
        for yy in (YB - 10, YB + 10):
            m -= cyl_z(M3, PL_Z0 - 1, PL_Z1 + 1, xx, yy)
    m -= box(XC - 7.0, XC - 3.0, YB - 12, YB + 12, PL_Z0 - 1, PL_Z1 + 1)  # flange clearance notch
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(M3T, PL_Z1 - 5, PL_Z1 + 1, XC + 9.0, yy)             # tower foot pilots
    for z in (126.0, 146.0):
        m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, XC, z)                     # J-arm flange pilots
    m -= cyl_y(4.2, H_Y0 - 1, H_Y1 + 1, XC, Z_RUN)                      # Rev 3.2: supply wire passes through the hanger plate
    m -= cyl_z(M3T, PL_Z1 - 5, PL_Z1 + 0.5, XC + F2_DX, F2_Y)           # Rev 3.2: F2 pulley stand-off pilot (heat-set insert)
    for xx in (XC - 16, XC + 16):
        for z in (194.0, 206.0, 218.0):
            m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, xx, z)                 # upper arm flange pilots
    return m

def build_08e():
    """X Tr8x2 nut tower, local = global. L profile in X-Z (wall + foot), 28 wide in Y"""
    m = box(XC - 3.0, XC + 3.0, YB - 14, YB + 14, PL_Z1, 185.0) + box(XC + 3.0, XC + 15.0, YB - 14, YB + 14, PL_Z1, PL_Z1 + 4)
    m -= cyl_x(10.4, XC - 4, XC + 16, YB, 173.0)
    m = hole_pcd_x(m, XC - 4, XC + 4, YB, 173.0)
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(M3, PL_Z1 - 1, PL_Z1 + 5, XC + 9.0, yy)
    return m

def build_08d():
    """upper arm (deepened to the new wire plane, 40 tall), bolts to the hanger plate front (prints upside down: Z=ARM_Z1 face on the bed)"""
    m = box(XC - 12, XC + 12, ARM_Y0, H_Y0 - 8, ARM_Z0, ARM_Z1)
    m += box(XC - 24, XC + 24, H_Y0 - 8, H_Y0, ARM_Z0, ARM_Z1)
    for xx in (XC - 16, XC + 16):
        for z in (194.0, 206.0, 218.0):
            m -= cyl_y(M3, H_Y0 - 9, H_Y0 + 1, xx, z)
    for y in NH_Y:
        m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, XC, y)                 # nozzle holder pilots
    for y in (Y_RET + 1.3, Y_RET + 5.8):
        m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, XC, y)                 # take-up bracket pilots
    return m

def nozzle_boss(ledge, y0, y1):
    top = ledge + POCKET_D
    b = box(XC - 10, XC + 10, y0, y1, ledge - 3.0, top)
    b -= cyl_z(6.8, ledge - 4, ledge + 0.01, XC, YW)
    b -= hexprism_z(POCKET_AF, ledge, top + 1, XC, YW)
    return b

def build_08c():
    """Rev 3.2: nozzle holder with F3 fork (horizontal-axis 623 pulley above the guide) and a 4 mm wire tunnel along Y"""
    s0, s1 = YW + 10.0, YW + 20.0
    py0 = YW + 11.5                                                     # plate front (181.5), clears F3 (Y 170..180)
    top = box(XC - 10, XC + 10, py0, YW + 34.5, ARM_Z0 - 8.0, ARM_Z0)
    stem = box(XC - 10, XC + 10, s0, s1, LEDGE_Z - 3.0, ARM_Z0)
    stem -= box(XC - 11, XC + 11, s0 - 1, py0, F3_Z - 9.0, ARM_Z0 + 1)  # notch the stem front above Z 166
    fork = box(XC - 10, XC - 2.4, YW - 2.0, py0 + 0.5, F3_Z - 9.0, ARM_Z0)   # single cheek (-X side); F3 is cantilevered on an M3 bolt
    fork -= cyl_x(M3, XC - 11, XC - 2.0, F3_Y, F3_Z)                    # F3 axle
    m = top + stem + fork + nozzle_boss(LEDGE_Z, YW - 6.0, s1) + nozzle_boss(G_LEDGE_Z, YW - 6.0, s1)
    for z0, z1 in ((104, 134), (150, 176)):
        m -= box(XC - 11, XC + 11, s0 + 3.0, s1 - 3.0, z0, z1)
    m -= box(XC - 2.0, XC + 2.0, YW - 3.0, YW + 36.0, Z_RUN - 2.0, Z_RUN + 2.0)      # wire tunnel (open groove under the plate, closed tunnel in the stem)
    for y in NH_Y:
        m -= cyl_z(M3, ARM_Z0 - 9, ARM_Z0 + 1, XC, y)
    return m

# ================= 09 lower under-pass arm, 09b pulley, 09d flange =================
def build_09():
    xl = lambda a: XC + a
    plate = prism_yz([(Y_BRG_F, J_Z0), (STEM_Y0, J_Z0), (STEM_Y0, 27.5), (Y_BRG_F, 27.5)], xl(-10.0), xl(-5.3))
    plate += cyl_x(20.0, xl(-10.0), xl(-5.3), Y_BRG_F, Z_BRG_F)
    rib = box(xl(-10), xl(10), Y_BRG_F, STEM_Y0, 1.5, 4.0)
    rail = box(xl(7.5), xl(10), Y_BRG_F, STEM_Y0, 1.5, 8.0)           # Rev 3: stiffening rail (U-channel) along the deepened under-pass
    stem = box(xl(-10), xl(10), STEM_Y0, STEM_Y1, J_Z0, ARCH_Z1)
    ribs = box(xl(-10), xl(-5.0), STEM_Y0 - 4, STEM_Y0, 20, 104) + box(xl(5.0), xl(10), STEM_Y0 - 4, STEM_Y0, 28, 104)   # Rev 3: edge ribs 5 wide (were 2.5)
    arch = box(xl(-10), xl(10), STEM_Y0, H_Y0, ARCH_Z0, ARCH_Z1)
    flange = box(xl(-10), xl(10), H_Y0 - 8.0, H_Y0, ARCH_Z0, 156.0)
    fair = box(xl(-6), xl(6), STEM_Y0 - 5.2, STEM_Y0, ARCH_Z0, ARCH_Z1)
    m = plate + rib + rail + stem + ribs + arch + flange + fair
    m -= cyl_z(3.0, ARCH_Z0 - 1, ARCH_Z1 + 1, XC, Y_RET)
    m -= box(xl(-1.0), xl(1.0), STEM_Y0 - 6, Y_RET, ARCH_Z0 - 1, ARCH_Z1 + 1)
    m -= cone_z(3.5, 1.5, ARCH_Z1 - 2.0, ARCH_Z1 + 0.001, XC, Y_RET)
    m -= cone_z(1.5, 3.5, ARCH_Z0 - 0.001, ARCH_Z0 + 2.0, XC, Y_RET)
    m -= cyl_x(M8, xl(-11), xl(-5), Y_BRG_F, Z_BRG_F)
    m -= cyl_x(M8, xl(-11), xl(-5), Y_PUL_R, Z_PUL_R)
    for z in (126.0, 146.0):
        m -= cyl_y(M3, H_Y0 - 9.0, H_Y0 + 1, XC, z)
    return m

def build_09b():
    zc = PUL_W / 2
    pts = [(4.2, 0), (11, 0), (11, zc - PUL_GROOVE), (10.0, zc), (11, zc + PUL_GROOVE), (11, PUL_W), (4.2, PUL_W)]
    return Manifold.revolve(CrossSection([pts]), SEG)

def build_09d():
    d = Manifold.cylinder(1.5, 13.0, 13.0, SEG) + Manifold.cylinder(0.3, 5.5, 5.5, SEG).translate([0, 0, 1.5])
    d -= Manifold.cylinder(3, 4.2, 4.2, SEG).translate([0, 0, -1])
    return d

# ================= 10 worm gearmotor take-up bracket =================
def build_10():
    yy0 = Y_RET - 2.2
    m = box(XC - 56, XC + 10, yy0, yy0 + 10.2, 182.0, 188.0)
    m += box(XC - 56, XC - 12, yy0 + 6.2, yy0 + 10.2, 128.0, 188.0)
    for y in (Y_RET + 1.3, Y_RET + 5.8):
        m -= cyl_z(M3, 181, 189, XC, y)
    for dx in (-15.5, 15.5):
        for dz in (-15.5, 15.5):
            m -= cyl_y(M3, yy0 + 5.0, yy0 + 11.0, XC - 34.0 + dx, TK_Z + dz)
    m -= cyl_y(12.0, yy0 + 5.0, yy0 + 11.0, XC - 34.0, TK_Z)
    return m

def build_15():
    """Uno + CNC shield tray: 86 x 70 x 4 plate on the bench, 4 bosses (d7 x 7 high, M3 self-tap), 4 corner mounting holes. Prints flat, no supports."""
    t = TRAY
    m = box(t["x0"], t["x1"], t["y0"], t["y1"], t["z0"], t["z1"])
    for hx, hy in UNO_HOLES:
        x, y = UNO_X0 + hx, UNO_Y0 + hy
        m += cyl_z(7.0, t["z1"] - 0.2, UNO_Z0, x, y)
        m -= cyl_z(M3T, UNO_Z0 - 6.0, UNO_Z0 + 0.1, x, y)
    for cx_ in (t["x0"] + 5.0, t["x1"] - 5.0):
        for cy_ in (t["y0"] + 5.0, t["y1"] - 5.0):
            m -= cyl_z(4.5, t["z0"] - 0.1, t["z1"] + 0.1, cx_, cy_)
    return m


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

# ================= export =
ROT = {  # eng -> print (x_p,y_p,z_p) rows; all det=+1
    "flat": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    "upside": [[1, 0, 0], [0, -1, 0], [0, 0, -1]],
    "xface": [[0, 1, 0], [0, 0, 1], [1, 0, 0]],     # X-min face on bed
    "xface_r": [[0, -1, 0], [0, 0, 1], [-1, 0, 0]], # X-max face on bed
    "yfront": [[0, 0, 1], [1, 0, 0], [0, 1, 0]],     # Y-min face on bed
    "yrear": [[1, 0, 0], [0, 0, 1], [0, -1, 0]],     # Y-max face on bed
}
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

LOCAL07B = ("r3_07b_edge_clamp_bar_x2.stl", build_07b, "flat", 2)
LOCAL07C = ("r3_07c_small_part_crossbar_x1.stl", build_07c, "flat", 1)
PARTS = [
    ("r3_02a_rear_gusset_left_x1.stl",              lambda: build_gusset("L"), "yfront", 1),
    ("r3_02b_rear_gusset_right_x1.stl",             lambda: build_gusset("R"), "yfront", 1),
    ("r3_04y_y_rear_end_block_trimmed_x1.stl",       build_04y, "auto", 1),
    ("r3_05_y_left_riser_bridge_x1.stl",             build_05, "yfront", 1),
    ("r3_05b_y_nut_tower_x1.stl",                    build_05b, "xface", 1),
    ("r3_06_y_right_roller_yoke_riser_bridge_x1.stl", build_06, "yfront", 1),
    ("r3_07_stationary_u_table_x1.stl",              build_07, "flat", 1),
    LOCAL07B, LOCAL07C,
    ("r3_08_moving_c_frame_carriage_x1.stl",         build_08, "xface", 1),
    ("r3_08c_upper_nozzle_holder_x1.stl",            build_08c, "xface", 1),
    ("r3_08d_upper_arm_x1.stl",                      build_08d, "upside", 1),
    ("r3_08e_x_nut_tower_x1.stl",                    build_08e, "yfront", 1),
    ("r3_09_lower_underpass_arm_x1.stl",             build_09, "xface", 1),
    ("r3_17_spool_shelf_bracket_x1.stl",            build_17, "xface", 1),
    ("r3_17b_spool_cradle_x1.stl",                  build_17b, "flat", 1),
    ("r3_09b_rear_abs_pulley_x2.stl",                build_09b, "flat", 2),
    ("r3_09d_ceramic_retainer_flange_x2.stl",        build_09d, "flat", 2),
    ("r3_10_worm_takeup_bracket_x1.stl",             build_10, "yrear", 1),
    ("r3_15_uno_cnc_shield_tray_x1.stl",             build_15, "flat", 1),
]
def _orient(eng, orient):
    tm = eng.copy()
    T = np.eye(4); T[:3, :3] = np.array(ROT[orient], float); tm.apply_transform(T)
    b0 = tm.bounds[0].copy(); tm.apply_translation(-b0)
    return tm, b0
if __name__ == "__main__":
    summ = []
    only = sys.argv[1:]
    for name, fn, orient, qty in PARTS:
        if only and not any(o in name for o in only): continue
        m = fn()
        eng = to_tm(m)
        eng_vol = float(eng.volume)
        eb = eng.bounds.copy()
        if orient == "auto":
            best = None
            for o in ROT:
                t_, b_ = _orient(eng, o)
                ov = check_overhangs(t_)
                score = (len(ov), t_.extents[2])
                if best is None or score < best[0]: best = (score, o)
            orient = best[1]
        tm, b0 = _orient(eng, orient)
        tm.export(OUT + name)
        bodies = len(tm.split(only_watertight=False)); ovh = check_overhangs(tm)
        ok = tm.is_watertight and tm.is_winding_consistent and bodies == 1 and abs(tm.bounds[0][2]) < 1e-4 and not ovh and tm.extents.max() <= 295
        rec = dict(file=name, qty=qty, orient=orient, watertight=bool(tm.is_watertight), winding=bool(tm.is_winding_consistent), bodies=bodies,
                   extents=[round(float(v), 1) for v in tm.extents], vol_cm3=round(eng_vol/1000, 2), est_abs_g=round(eng_vol/1000*1.04*0.55, 1),
                   overhangs_gt8mm=ovh, ok=bool(ok), eng_bounds=[[round(float(v), 2) for v in r] for r in eb], drop_shift=[round(float(v),4) for v in (-b0)], rot=ROT[orient])
        summ.append(rec)
        print("PASS" if ok else "FAIL", name, rec["extents"], rec["vol_cm3"], "bodies", bodies, "wt", tm.is_watertight, "ovh", ovh)
    if not only: json.dump(summ, open(OUT + "build_summary.json", "w"), indent=2)
