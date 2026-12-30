"""Rev 3 printable parts (engineering frame, nominal pose) + export with support-free print orientations."""
import sys, json
sys.path.insert(0, "project files")
from r3_lib import *

# ================= 01 beam post (x2): U-channel, open to +Y, M5 end plates =================
def build_post(side):
    x0 = 30.0 if side == "L" else 260.0
    x1 = x0 + 40.0
    m = box(x0, x1, 275, 305, 20, 128)
    m -= box(x0 + 4, x1 - 4, 279, 306, 26, 122)             # cavity open to +Y (rear)
    for z in (50.0, 80.0, 105.0):
        m += box(x0 + 4, x1 - 4, 279, 305, z - 2, z + 2)     # cross ribs
    for xx in (x0 + 10, x1 - 10):
        m -= cyl_z(M5, 19, 28, xx, 290)                      # to bar_Rr T-slot (bottom)
        m -= cyl_z(M5, 120, 129, xx, 290)                    # to beam T-slot (top)
    return m

# ================= 02 rear electronics stand-off strips =================
def build_strip(x0, x1):
    m = box(x0, x1, 300, 310, 128, 148)
    for xx in (x0 + 10, x1 - 10):
        m -= cyl_y(M5, 299, 311, xx, 138)                    # to beam rear T-slot
    for xx in (x0 + 25, x1 - 25):
        m -= cyl_y(M5, 299, 311, xx, 138)                    # box backplate fasteners
    return m

# ================= 05 Y left carriage riser + bridge over the tank rim =================
CY0 = YT_NOM + 0.5 * SIDE_BAR_L   # 145.0  carriage / hanger centre Y
def build_05():
    cy = CY0
    m = box(-3.5, 30.5, cy - 24, cy + 24, 33, 39)
    m += box(22.5, 30.5, cy - 24, cy + 24, 33, 118)
    m += box(22.5, 52.0, cy - 24, cy + 24, 106, 118)
    m += box(45.0, 52.0, cy - 24, cy + 24, 41, 118)
    m += prism_xz([(30.5, 33), (30.5, 70), (45.0, 41)], cy - 24, cy + 24) if False else Manifold()
    for xx in (0.0, 20.0):
        for dy in (-10.0, 10.0):
            m -= cyl_z(M3, 32, 40, xx, cy + dy)
    m -= box(-1.5, 21.5, cy - 7, cy - 3, 32, 40)              # clearance notch for the Tr8x2 flange
    for dy in (-16.0, 16.0):
        m -= cyl_z(M3T, 41, 54, 48.5, cy + dy)                # leg bottom pilots (screw up through table ledge)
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

# ================= 06 Y right roller yoke + riser + bridge (608-ZZ rollers on bar_R) =================
def build_06():
    cy = CY0
    m = box(299.5, 347.2, cy - 30, cy + 30, 43, 49)
    m += box(312.8, 319.4, cy - 30, cy + 30, 8, 49)
    m += box(340.6, 347.2, cy - 30, cy + 30, 8, 49)
    m += box(299.5, 307.5, cy - 30, cy + 30, 43, 118)
    m += box(278.0, 307.5, cy - 30, cy + 30, 106, 118)
    m += box(278.0, 285.0, cy - 30, cy + 30, 41, 118)
    for dy in (-20.0, 20.0):
        m -= cyl_x(M8, 311, 349, cy + dy, 31.0)
    for dy in (-16.0, 16.0):
        m -= cyl_z(M3T, 41, 54, 281.5, cy + dy)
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
def build_07():
    yt = YT_NOM
    m = box(45, 66, yt, yt + SIDE_BAR_L, LZ0, LZ1) + box(264, 285, yt, yt + SIDE_BAR_L, LZ0, LZ1)
    m += box(45, 285, yt, yt + FRONT_BAR_T, LZ0, LZ1)
    # side T-slot rows (two segments each)
    for xc in (55.5, 274.5):
        m = tslot_y(m, xc, yt + 22, yt + 46)
        m = tslot_y(m, xc, yt + 50, yt + 74)
        m = tslot_y(m, xc, yt + 78, yt + 92)  if False else m
    # front bar slot row (4 segments)
    for x0, x1 in ((56, 112), (116, 166), (170, 220), (224, 270)):
        m = tslot_x(m, yt + 7.0, x0, x1)
    cb = lambda m_, x, y: m_ - cyl_z(M3, LZ0 - 1, LZ1 + 1, x, y) - cyl_z(6.5, LZ0 - 1, LZ0 + 2.0, x, y)
    for dy in (-16.0, 16.0):
        m = cb(m, 48.5, CY0 + dy + (yt - YT_NOM))
        m = cb(m, 281.5, CY0 + dy + (yt - YT_NOM))
    return m

def build_07b():
    """strap clamp, local frame: heel y=0 (jack screw), toe y=24 (rests on part top), bottom z=0"""
    m = box(-6, 6, 0, 24, 0, 6)
    m -= box(-1.7, 1.7, 5.0, 10.0, -1, 7)                     # M3 slot (screw at y=7.5 -> front T-slot row)
    m -= cyl_z(M3T, -1, 7, 0.0, 1.5)                          # M3 heel jack screw (tapped)
    m -= box(-5.0, 5.0, 19.5, 24.0, -1, 0.35)                 # 0.25 mm stainless shim pocket under the toe (+ contact)
    return m

def build_07c():
    """crossbar, local frame: X 52.5..277.5, Y 0..20, Z 0..8"""
    m = box(52.5, 277.5, 0, 20, 0, 8)
    for x0, x1 in ((75, 125), (129, 201), (205, 255)):
        m -= box(x0, x1, 7.0, 13.0, -1, 3.4)
        m -= box(x0, x1, 8.3, 11.7, 3.3, 9)
    for xx in (55.5, 274.5):
        m -= cyl_z(M3, -1, 9, xx, 10.0)
        m -= cyl_z(6.5, 5.0, 9, xx, 10.0)
    return m

# ================= 08 moving C-frame saddle (carriage plate + hanger plate + skirts) =================
def build_08():
    x0, x1 = XC - 24, XC + 24
    m = box(x0, x1, H_Y0, 309.0, PL_Z0, PL_Z1)                          # saddle plate over the MGN12H block
    m += box(x0, x1, 271.0, 276.0, 149.5, PL_Z0) + box(XC - 16, XC + 16, 304.0, 309.0, 149.5, PL_Z0)  # wrap-around skirts (0.5 mm from block)
    m += box(x0, x1, H_Y0, H_Y1, H_Z0, H_Z1)                            # hanger plate (J-arm + upper arm bolt to its front)
    m += prism_yz([(H_Y0, 130), (H_Y0 - 0.0, H_Z0), (H_Y1, H_Z0), (H_Y1 + 18, PL_Z0 - 8), (H_Y1 + 18, PL_Z0)], x0, x1) if False else Manifold()
    m += prism_yz([(H_Y1, 150.0), (275.0, PL_Z0), (H_Y1, PL_Z0)], x0, x1)   # 45deg gusset hanger -> plate
    for xx in (XC - 10, XC + 10):
        for yy in (YB - 10, YB + 10):
            m -= cyl_z(M3, PL_Z0 - 1, PL_Z1 + 1, xx, yy)
    m -= box(XC - 7.0, XC - 3.0, 278, 302, PL_Z0 - 1, PL_Z1 + 1)       # flange clearance notch
    for xx in (XC + 9.0,):
        for yy in (YB - 10, YB + 10):
            m -= cyl_z(M3T, PL_Z1 - 5, PL_Z1 + 1, xx + 0.0, yy) if False else Manifold()
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(M3T, PL_Z1 - 5, PL_Z1 + 1, XC + 9.0, yy)             # tower foot pilots
    for z in (126.0, 146.0):
        m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, XC, z)                     # J-arm flange pilots
    for xx in (XC - 16, XC + 16):
        for z in (194.0, 206.0):
            m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, xx, z)                 # upper arm flange pilots
    return m

def build_08e():
    """X Tr8x2 nut tower, local = global. L profile in X-Z (wall + foot), 28 wide in Y"""
    m = box(XC - 3.0, XC + 3.0, 276, 304, PL_Z1, 185.0) + box(XC + 3.0, XC + 15.0, 276, 304, PL_Z1, PL_Z1 + 4)
    m -= cyl_x(10.4, XC - 4, XC + 16, YB, 173.0)
    m = hole_pcd_x(m, XC - 4, XC + 4, YB, 173.0)
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(M3, PL_Z1 - 1, PL_Z1 + 5, XC + 9.0, yy)
    return m

def build_08d():
    """upper arm, bolts to the hanger plate front (prints upside down: Z=212 face on the bed)"""
    m = box(XC - 10, XC + 10, ARM_Y0, H_Y0 - 8, ARM_Z0, ARM_Z1)
    m += box(XC - 24, XC + 24, H_Y0 - 8, H_Y0, ARM_Z0, ARM_Z1)
    for xx in (XC - 16, XC + 16):
        for z in (194.0, 206.0):
            m -= cyl_y(M3, H_Y0 - 9, H_Y0 + 1, xx, z)
    for y in (YOKE_Y0 + 7.0, YOKE_Y1 - 8.0):
        m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, XC, y)                 # spool yoke pilots
    for y in (159.0, 183.0):
        m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, XC, y)                 # nozzle holder pilots
    for y in (242.5, 247.0):
        pass
    return m

def build_08b():
    plate = box(XC + YOKE_X0 - CHEEK_T, XC + YOKE_X1 + CHEEK_T, YOKE_Y0, YOKE_Y1, ARM_Z0 - 6.0, ARM_Z0)
    m = plate
    for xa, xb in ((YOKE_X0 - CHEEK_T, YOKE_X0), (YOKE_X1, YOKE_X1 + CHEEK_T)):
        c = prism_yz([(YOKE_Y0, ARM_Z0), (YOKE_Y1, ARM_Z0), (SP_Y + 13, SP_Z + 6), (SP_Y - 13, SP_Z + 6)], XC + xa, XC + xb)
        c += cyl_x(26.0, XC + xa, XC + xb, SP_Y, SP_Z)
        m += c
    m -= cyl_x(M8, XC + YOKE_X0 - CHEEK_T - 1, XC + YOKE_X1 + CHEEK_T + 1, SP_Y, SP_Z)
    for y in (YOKE_Y0 + 7.0, YOKE_Y1 - 8.0):
        m -= cyl_z(M3, ARM_Z0 - 7, ARM_Z0 + 1, XC, y)
    return m

def nozzle_boss(ledge, y0, y1):
    top = ledge + POCKET_D
    b = box(XC - 10, XC + 10, y0, y1, ledge - 3.0, top)
    b -= cyl_z(6.8, ledge - 4, ledge + 0.01, XC, YW)
    b -= hexprism_z(POCKET_AF, ledge, top + 1, XC, YW)
    return b

def build_08c():
    s0, s1 = YW + 10.0, YW + 20.0
    top = box(XC - 10, XC + 10, 154.0, 190.0, ARM_Z0 - 8.0, ARM_Z0)
    stem = box(XC - 10, XC + 10, s0, s1, LEDGE_Z - 3.0, ARM_Z0)
    m = top + stem + nozzle_boss(LEDGE_Z, YW - 6.0, s1) + nozzle_boss(G_LEDGE_Z, YW - 6.0, s1)
    for z0, z1 in ((104, 134), (150, 176)):
        m -= box(XC - 11, XC + 11, s0 + 3.0, s1 - 3.0, z0, z1)
    for y in (159.0, 183.0):
        m -= cyl_z(M3, ARM_Z0 - 9, ARM_Z0 + 1, XC, y)
    return m

# ================= 09 lower under-pass arm, 09b pulley, 09d flange =================
def build_09():
    xl = lambda a: XC + a
    plate = prism_yz([(Y_BRG_F, J_Z0), (STEM_Y0, J_Z0), (STEM_Y0, 27.5), (Y_BRG_F, 27.5)], xl(-10.0), xl(-5.3))
    plate += cyl_x(20.0, xl(-10.0), xl(-5.3), Y_BRG_F, Z_BRG_F)
    rib = box(xl(-10), xl(10), Y_BRG_F, STEM_Y0, 1.5, 4.0)
    stem = box(xl(-10), xl(10), STEM_Y0, STEM_Y1, J_Z0, ARCH_Z1)
    ribs = box(xl(-10), xl(-7.5), STEM_Y0 - 4, STEM_Y0, 20, 104) + box(xl(7.5), xl(10), STEM_Y0 - 4, STEM_Y0, 28, 104)
    arch = box(xl(-10), xl(10), STEM_Y0, H_Y0, ARCH_Z0, ARCH_Z1)
    flange = box(xl(-10), xl(10), 244.0, H_Y0, ARCH_Z0, 156.0)
    fair = box(xl(-6), xl(6), STEM_Y0 - 5.2, STEM_Y0, ARCH_Z0, ARCH_Z1)
    m = plate + rib + stem + ribs + arch + flange + fair
    m -= cyl_z(3.0, ARCH_Z0 - 1, ARCH_Z1 + 1, XC, Y_RET)
    m -= box(xl(-1.0), xl(1.0), STEM_Y0 - 6, Y_RET, ARCH_Z0 - 1, ARCH_Z1 + 1)
    m -= cone_z(3.5, 1.5, ARCH_Z1 - 2.0, ARCH_Z1 + 0.001, XC, Y_RET)
    m -= cone_z(1.5, 3.5, ARCH_Z0 - 0.001, ARCH_Z0 + 2.0, XC, Y_RET)
    m -= cyl_x(M8, xl(-11), xl(-5), Y_BRG_F, Z_BRG_F)
    m -= cyl_x(M8, xl(-11), xl(-5), Y_PUL_R, Z_PUL_R)
    for z in (126.0, 146.0):
        m -= cyl_y(M3, 243.0, H_Y0 + 1, XC, z)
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
    m = box(XC - 56, XC + 10, 239.0, 249.2, 182.0, 188.0)
    m += box(XC - 56, XC - 12, 245.2, 249.2, 128.0, 188.0)
    m += prism_xz([(XC - 12, 160), (XC - 12, 182), (XC - 3, 182)], 245.2, 249.2) if False else Manifold()
    for y in (242.5, 247.0):
        m -= cyl_z(M3, 181, 189, XC, y)
    for dx in (-15.5, 15.5):
        for dz in (-15.5, 15.5):
            m -= cyl_y(M3, 244.0, 250.0, XC - 34.0 + dx, TK_Z + dz)
    m -= cyl_y(12.0, 244.0, 250.0, XC - 34.0, TK_Z)
    return m

# ================= export =================
ROT = {  # eng -> print (x_p,y_p,z_p) rows; all det=+1
    "flat": [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
    "upside": [[1, 0, 0], [0, -1, 0], [0, 0, -1]],
    "xface": [[0, 1, 0], [0, 0, 1], [1, 0, 0]],     # X-min face on bed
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
    ("r3_01_beam_post_x2.stl",                       lambda: build_post("L"), "yfront", 2),
    ("r3_02a_rear_standoff_strip_90mm_x1.stl",       lambda: build_strip(75.0, 165.0), "xface", 1),
    ("r3_02b_rear_standoff_strip_100mm_x1.stl",      lambda: build_strip(170.0, 270.0), "xface", 1),
    ("r3_05_y_left_riser_bridge_x1.stl",             build_05, "yfront", 1),
    ("r3_05b_y_nut_tower_x1.stl",                    build_05b, "xface", 1),
    ("r3_06_y_right_roller_yoke_riser_bridge_x1.stl", build_06, "yfront", 1),
    ("r3_07_stationary_u_table_x1.stl",              build_07, "flat", 1),
    LOCAL07B, LOCAL07C,
    ("r3_08_moving_c_frame_carriage_x1.stl",         build_08, "xface", 1),
    ("r3_08b_supply_spool_yoke_x1.stl",              build_08b, "upside", 1),
    ("r3_08c_upper_nozzle_holder_x1.stl",            build_08c, "xface", 1),
    ("r3_08d_upper_arm_x1.stl",                      build_08d, "upside", 1),
    ("r3_08e_x_nut_tower_x1.stl",                    build_08e, "yfront", 1),
    ("r3_09_lower_underpass_arm_x1.stl",             build_09, "xface", 1),
    ("r3_09b_rear_abs_pulley_x2.stl",                build_09b, "flat", 2),
    ("r3_09d_ceramic_retainer_flange_x2.stl",        build_09d, "flat", 2),
    ("r3_10_worm_takeup_bracket_x1.stl",             build_10, "yrear", 1),
]
if __name__ == "__main__":
    summ = []
    for name, fn, orient, qty in PARTS:
        m = fn()
        eng = to_tm(m)
        eng_vol = float(eng.volume)
        eb = eng.bounds.copy()
        tm = eng.copy()
        T = np.eye(4); T[:3, :3] = np.array(ROT[orient], float)
        tm.apply_transform(T)
        b0 = tm.bounds[0].copy(); tm.apply_translation(-b0)
        tm.export(OUT + name)
        bodies = len(tm.split(only_watertight=False)); ovh = check_overhangs(tm)
        ok = tm.is_watertight and tm.is_winding_consistent and bodies == 1 and abs(tm.bounds[0][2]) < 1e-4 and not ovh and tm.extents.max() <= 295
        rec = dict(file=name, qty=qty, orient=orient, watertight=bool(tm.is_watertight), winding=bool(tm.is_winding_consistent), bodies=bodies,
                   extents=[round(float(v), 1) for v in tm.extents], vol_cm3=round(eng_vol/1000, 2), est_abs_g=round(eng_vol/1000*1.04*0.55, 1),
                   overhangs_gt8mm=ovh, ok=bool(ok), eng_bounds=[[round(float(v), 2) for v in r] for r in eb], drop_shift=[round(float(v),4) for v in (-b0)], rot=ROT[orient])
        summ.append(rec)
        print("PASS" if ok else "FAIL", name, rec["extents"], rec["vol_cm3"], "bodies", bodies, "wt", tm.is_watertight, "ovh", ovh)
    json.dump(summ, open(OUT + "build_summary.json", "w"), indent=2)
