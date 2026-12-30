import math
"""Rev 3 (portrait tank) printable parts (engineering frame, nominal pose) + export with support-free print orientations."""
import sys, json
sys.path.insert(0, "project files")
from r3_lib import *
from r3_lib import _ccw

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
FL_R = 11.3   # Tr8x2 flange (dia 22) clearance radius
def flange_pocket_y(cx, cz, y0, y1):
    """flange scallop (cylinder) + 45 deg conical roof so the pocket has no flat bridge (prints with y rising)"""
    return cyl_y(2 * FL_R, y0, y1, cx, cz) + Manifold.cylinder(FL_R, FL_R, 0.0, 96).rotate([-90, 0, 0]).translate([cx, y1, cz])
def flange_pocket_x(cy, cz, x0, x1):
    return cyl_x(2 * FL_R, x0, x1, cy, cz) + Manifold.cylinder(FL_R, FL_R, 0.0, 96).rotate([0, 90, 0]).translate([x1, cy, cz])

# ---- Rev 3.5c: side-entry M3 captive-nut slots in the U-table legs (replace dia 2.6 pilots that threaded into plastic) ----
CN_AF = 5.60        # slot width across flats (nut 5.43 AF); tightened from 5.75 per the designer
CN_H = 2.80         # slot height (nut 2.4 thick)
CN_Z0 = 44.0        # slot floor: 3.0 mm solid ABS above the leg bottom Z 41.0
CN_BORE = 3.3       # clearance bore
CN_BORE_TOP = 58.0  # blind top of the tip-clearance bore above the slot
CN_PAD = 2.5        # outboard pad so the slot can be closed at the outboard end (closed end wall 2.5)
CN_PAD_TOP = 52.0
def captive_leg(m, cy, xo, xi, sgn, y0, y1):
    """xo = outboard leg face, xi = inboard leg face, sgn = +1 if outboard is +X. Slot opens on the INBOARD face,
    runs along X, closed at the outboard leg face by the outboard pad."""
    xp0, xp1 = sorted((xo, xo + sgn * CN_PAD))
    m += box(xp0, xp1, y0, y1, 41.0, CN_PAD_TOP)
    xc = 0.5 * (xo + xi)
    for dy in (-16.0, 16.0):
        yy = cy + dy
        a, b = sorted((xo, xi + (0.2 if xi > xo else -0.2)))
        m -= box(a, b, yy - CN_AF / 2, yy + CN_AF / 2, CN_Z0, CN_Z0 + CN_H)
        m -= cyl_z(CN_BORE, 40.5, CN_BORE_TOP, xc, yy)
    return m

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
    m -= box(-3.6, 63.3, cy - 24.1, cy - 22.0, 32.9, 118.1)     # Rev 3.3g: whole front (saddle, riser, leg) trimmed to cy-22 so the front face is the print bed and r3_05b is flush; brass nut hangs in open air; no flange pocket
    m = captive_leg(m, cy, TB_X0, lx1, -1.0, cy - 22.0, cy + 24.0)   # Rev 3.5c captive nuts (outboard = -X before the export mirror)
    return m

# Rev 3.5f nut-bracket constants (shared by r3_05b and r3_08e)
NB_PILOT = 2.6        # M3 pilot, drill out to 3.2 (1/8 in) as on Rev 3.3i
NB_FIL_R = 1.0        # concave fillet radius along the inside wall/foot corner
NB_HEAD_CLR = 6.6     # relief in the fillet around the proud M3 flange-bolt heads (head dia 5.5)

def build_05b():
    """Y Tr8x2 nut bracket, Rev 3.5f. Rev 3.3i features (2.6 pilots, inside-corner reinforcement) on the Rev 3.4 mirrored part,
    but WITHOUT the Rev 3.3i dia 6.2 x 3.0 counterbores: those left only 0.40 mm of wall to the dia 9 bore and punched through.
    Flange bolt heads now sit proud on the rear face (Y cy-16); use M3x10 so the thread reaches the full 3.5 mm brass flange.
    Centre bore round dia 9.0 (the -X teardrop apex broke into the Left hole). Bore-to-pilot wall 2.20 mm (1.90 after drilling to 3.2).
    Inside corner: concave R1.0 fillet, relieved by dia 6.6 around the Left/Right bolt heads (proud heads start 0.25 mm above the foot top).
    Prints xface (X-min face on bed) after the Rev 3.4 mirror, upright, support-free."""
    cy = CY0
    m = box(-3.5, 22.3, cy - 22, cy - 16, 39.0, 58.0)
    m += box(-3.5, 22.3, cy - 16, cy - 4, 39.0, 42.0)
    f = box(-3.5, 22.3, cy - 16, cy - 16 + NB_FIL_R, 42.0, 42.0 + NB_FIL_R) - cyl_x(2 * NB_FIL_R, -3.6, 22.4, cy - 16 + NB_FIL_R, 42.0 + NB_FIL_R)
    for xx in (2.0, 18.0):
        f -= cyl_y(NB_HEAD_CLR, cy - 16.5, cy - 14.0, xx, 45.0)
    m += f
    m -= cyl_y(9.0, cy - 23, cy - 15.9, 10.0, 45.0)            # round centre bore through the wall
    m -= cyl_y(9.0, cy - 16.01, cy - 3.9, 10.0, 45.0)          # screw groove through the foot top
    for xx, zz in ((10.0, 53.0), (2.0, 45.0), (18.0, 45.0)):
        m -= cyl_y(NB_PILOT, cy - 23, cy - 15, xx, zz)         # flange bolt pilots, no counterbore
    for xx in (0.0, 20.0):
        m -= cyl_z(NB_PILOT, 38, 43, xx, cy - 10)             # foot bolts into the front MGN12H holes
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
    m = captive_leg(m, cy, TB_X1, rl0, +1.0, cy - 30.0, cy + 30.0)   # Rev 3.5c captive nuts (outboard = +X before the scene mirror)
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
HANGER_ROWS = ((16.0, 206.0), (16.0, 218.0), (20.5, 194.0))   # upper-arm flange bolt pattern (|dx| from XC, Z); the 194 row sits outside the wire fan
CRADLE_SCREWS = ((XC - 13.0, 308.5), (XC + 13.0, 308.5))             # vertical M3 into the saddle plate (cradle front tabs)
DOWEL_D = 5.12                                                      # Rev 3.5: printed bore for 4.99 mm dowel (snug hand press)
DOWEL_Y = 303.5
CRADLE_TIE_X = (XC - 8.5, XC + 8.5)                                 # horizontal M3 from the hanger front into the cradle feet
CRADLE_TIE_Z = 170.0
def build_08():
    x0, x1 = XC - 24, XC + 24
    m = box(x0, x1, H_Y0, YB + 19, PL_Z0, PL_Z1)                       # saddle plate over the MGN12H block
    m += box(x0, x1, YB - 19, YB - 14, 149.5, PL_Z0) + prism_xz([(XC - 24, PL_Z0 + 0.01), (XC + 24, PL_Z0 + 0.01), (XC + 12.5, 149.5), (XC - 12.5, 149.5)], YB + 14, YB + 19)  # wrap-around skirts (rear one has 45 deg ends so it prints without a cantilever)
    m += box(x0, x1, H_Y0, H_Y1, H_Z0, H_Z1)                            # hanger plate (J-arm + upper arm bolt to its front)
    m += box(x0, x1, H_Y1 - 0.01, YB - 14, 149.5, PL_Z0 + 0.01)         # Rev 3.3e: solid saddle-to-hanger block (replaces the 45 deg gusset and its V notch)
    for xx in (XC - 10, XC + 10):
        for yy in (YB - 10, YB + 10):
            m -= tear_z(M3, PL_Z0 - 1, PL_Z1 + 1, xx, yy)
    m -= box(XC + 22.0, XC + 24.1, YB - 16.0, YB + 16.0, 149.4, PL_Z1 + 0.1)   # Rev 3.3f: right edge notched to XC+22 so the flipped r3_08e is flush and the brass nut hangs in open air; no flange pocket
    for z in (126.0, 146.0):
        m -= tear_y(M3T, H_Y0 - 1, H_Y0 + 10, XC, z)                    # J-arm flange pilots (teardrop, X is print-up)
    m -= wire_fan(True)                                                  # Rev 3.3e: flared wire window for every spool fill level and axial position
    for dx, z in HANGER_ROWS:
        for xx in (XC - dx, XC + dx):
            m -= tear_y(M3T, H_Y0 - 1, H_Y0 + 10, xx, z)                # upper arm flange pilots
    for xx, yy in CRADLE_SCREWS:
        m -= tear_z(M3T, PL_Z1 - 5, PL_Z1 + 1, xx, yy)                  # spool cradle screws (heat-set / self-tap), teardrop (X is print-up)
    for xx in (XC - 13.0, XC + 13.0):
        m -= tear_z(DOWEL_D, PL_Z1 - 6.0 + 1.0, PL_Z1 + 0.1, xx, DOWEL_Y)   # Rev 3.5: 4.99 x 16 dowel, blind 5.0 deep (1.0 floor over the MGN12H)
    for xx in CRADLE_TIE_X:
        m -= tear_y(M3, H_Y0 - 1, H_Y1 + 1, xx, CRADLE_TIE_Z)           # cradle tie screws pass through the hanger plate
    for xx in TK_MOUNT_X:
        m -= tear_y(M3, H_Y0 - 1, H_Y1 + 1, xx, TK_MOUNT_Z)             # Rev 3.5e: M3 x 20 through bolts from the r3_10 foot, nuts on the hanger back face (X is print-up)
    return m

def build_08e():
    """X Tr8x2 nut bracket, Rev 3.5f: Rev 3.3i Y-bracket features mirrored onto X (2.6 pilots, inside-corner fillet), without counterbores.
    Wall X 166..172, foot X 154..166, Z 167..170. Flange bolt heads sit proud on the rear face X 166 (M3x10).
    Centre bore round dia 9.0 (the +Y teardrop broke into the Right hole). Bore-to-pilot wall 2.20 mm (1.90 after drilling to 3.2).
    Concave R1.0 fillet along the inside corner X 166 / Z 170, relieved by dia 6.6 around the Left/Right bolt heads.
    Prints yfront (Y-min face on bed), upright, support-free."""
    m = box(166.0, 172.0, YB - 14, YB + 14, 167.0, 186.0)
    m += box(154.0, 166.0, YB - 14, YB + 14, 167.0, 170.0)
    f = box(166.0 - NB_FIL_R, 166.0, YB - 14, YB + 14, 170.0, 170.0 + NB_FIL_R) - cyl_y(2 * NB_FIL_R, YB - 14.1, YB + 14.1, 166.0 - NB_FIL_R, 170.0 + NB_FIL_R)
    for yy in (YB - 8.0, YB + 8.0):
        f -= cyl_x(NB_HEAD_CLR, 164.0, 166.5, yy, 173.0)
    m += f
    m -= cyl_x(9.0, 165.9, 173.0, YB, 173.0)
    m -= cyl_x(9.0, 153.9, 166.01, YB, 173.0)
    for yy, zz in ((YB, 181.0), (YB - 8.0, 173.0), (YB + 8.0, 173.0)):
        m -= cyl_x(NB_PILOT, 165.0, 173.0, yy, zz)
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(NB_PILOT, PL_Z1 - 1, 171.0, XC + 10.0, yy)
    return m

TK_BOLTS = ((XC - 21.0, H_Y0 - 4.0), (XC - 16.0, H_Y0 - 4.0))      # take-up bracket screws (from the top of the arm into inserts in r3_10), left of the wire fan
def build_08d():
    """upper arm (Rev 3.3e: widened to 40 mm behind Y 205 so the underside wire channel leaves 8 mm side walls; bolts to the hanger plate front; prints upside down)"""
    c = XC
    poly = [(c - 12, ARM_Y0), (c + 12, ARM_Y0), (c + 12, 205.0), (c + 20, 213.0), (c + 20, H_Y0 - 8), (c + 24, H_Y0 - 8), (c + 24, H_Y0), (c - 24, H_Y0), (c - 24, H_Y0 - 8), (c - 20, H_Y0 - 8), (c - 20, 213.0), (c - 12, 205.0)]
    m = Manifold.extrude(CrossSection([_ccw(poly)]), ARM_Z1 - ARM_Z0).translate([0, 0, ARM_Z0])
    for dx, z in HANGER_ROWS:
        for xx in (XC - dx, XC + dx):
            m -= tear_y(M3, H_Y0 - 9, H_Y0 + 1, xx, z, 0.0, -1.0)       # print-up is -Z (arm prints upside down)
    for y in NH_Y:
        for xx in (XC - 7.0, XC + 7.0):
            m -= tear_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, xx, y, 0.0, -1.0)  # nozzle holder pilots; Rev 3.5 prints yrear (print-up -Y), teardrop toward -Y
    # Rev 3.5e: old vertical take-up screws (X 129 / 134, Y 288) removed; r3_10 now bolts to the r3_08 hanger plate
    m -= wire_fan(False)                                                  # underside channel for the supply wire
    # Rev 3.5: trim the front nose (was Y 130) back to Y 179.5, just ahead of the r3_08c top plate (Y 181.5) and its bolts (Y 186, 198);
    # side profile tapers from full 40 mm height at Y 222 down to Z 206 at the nose, with a rounded nose (R 6 about Y 185.5, Z 200).
    # Rev 3.5e: rounded nose (which bulged up to Z 206.9 above the straight taper line) replaced by one straight taper from the nose top (Y 179.5, Z 200) to (Y 222, Z 228).
    prof = [(120.0, 187.0), (179.5, 187.0), (179.5, 200.0)]
    prof += [(222.0, 228.0), (300.0, 228.0), (300.0, 180.0), (120.0, 180.0)]
    m = m ^ prism_yz(prof, 120.0, 180.0)
    # Rev 3.5: side notch in the left wall (open to -X and to the top) for the upright 5840-31ZY motor cylinder
    # (X 103.2..134.2, Y 251.7..282.7, Z 188..250); 1.6 mm side clearance, 1.5 mm in Y; leaves >= 3.9 mm of wall beside the wire channel.
    m -= box(124.0, 135.8, 250.2, 284.2, 187.0, 229.0)
    # yrear print: 45 deg ramp where the left wall resumes at the front end of the notch (no flat start in air)
    m -= Manifold.extrude(CrossSection([_ccw([(124.0, 250.3), (135.8, 250.3), (130.0, 244.5), (124.0, 244.5)])]), 42.0).translate([0, 0, 187.0])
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
    # Rev 3.5e: upper guide nozzle boss (G_LEDGE_Z) removed, only the lower power-feed MK8 nozzle (LEDGE_Z, tip Z 95) stays;
    # the two side-open weight-saving pockets in the stem (Z 104..134 and Z 150..176) removed so the stem is solid.
    m = top + stem + fork + nozzle_boss(LEDGE_Z, YW - 6.0, s1)
    m -= box(XC - 2.0, XC + 2.0, YW - 3.0, YW + 36.0, Z_RUN - 2.0, Z_RUN + 2.0)      # wire tunnel (open groove under the plate, closed tunnel in the stem)
    for y in NH_Y:
        for xx in (XC - 7.0, XC + 7.0):
            m -= tear_z(M3, ARM_Z0 - 9, ARM_Z0 + 1, xx, y)
    m -= wire_fan(True)                                                  # Rev 3.3e: wire arrives from the carriage spool, flared passage through the top plate and stem
    return m

def build_08f():
    """Carriage spool cradle (Rev 3.3e): two web posts with M8 axle boss at (Y 336, Z 218), feet bolted to the saddle plate (2 M3 down) and to the hanger plate (2 M3 from the front), rear tie bar. Prints flat, no supports."""
    import shapely.geometry as sg
    yc, zc = SPOOL_YC, SPOOL_ZC
    foot = sg.Polygon([(H_Y1, PL_Z1), (352.0, PL_Z1), (352.0, PL_Z1 + 6.0), (H_Y1, PL_Z1 + 6.0)])
    web = sg.Point(yc, zc).buffer(13.5, 48).union(foot).convex_hull
    web_pts = list(web.exterior.coords)[:-1]
    xl0, xr1 = XC - 24, XC + 24
    m = prism_yz(web_pts, xl0, xl0 + 6.0) + prism_yz(web_pts, xr1 - 6.0, xr1)
    m += box(xl0, XC - 6.0, H_Y1, H_Y1 + 13.0, PL_Z1, PL_Z1 + 6.0) + box(XC + 6.0, xr1, H_Y1, H_Y1 + 13.0, PL_Z1, PL_Z1 + 6.0)   # front tabs (screws down into the saddle)
    m += box(xl0, xr1, 346.0, 352.0, PL_Z1, PL_Z1 + 8.0)                                                                     # rear tie bar
    m -= tear_x(M8, xl0 - 1, xr1 + 1, yc, zc, 0.0, 1.0)
    m -= prism_yz([(323.0, PL_Z1 - 1.0), (337.0, PL_Z1 - 1.0), (337.0, 177.0), (330.0, 184.0), (323.0, 177.0)], xl0 - 1, xr1 + 1)   # pointed-arch tunnel for the X lead screw (Y 326..334, Z 169..177), 45 deg roof
    for xx, yy in CRADLE_SCREWS:
        m -= cyl_z(M3, PL_Z1 - 1, PL_Z1 + 7, xx, yy)
    # Rev 3.5: 4.99 x 16 mm steel dowels locating r3_08f on the r3_08 saddle plate, at (XC +-13, DOWEL_Y 303.5), beside the M3 screws.
    # Boss dia 9.5 on the front tab top (Z 173) up to Z 178; bore dia 5.12 through boss + tab (11.0) + 5.0 blind into the saddle = 16.0.
    for xx in (XC - 13.0, XC + 13.0):
        m += cyl_z(9.5, PL_Z1 + 5.9, PL_Z1 + 11.0, xx, DOWEL_Y) ^ box(xx - 6.0, xx + 6.0, H_Y1, DOWEL_Y + 3.1, PL_Z1 + 5.9, PL_Z1 + 11.0)   # clipped to Y 300.0..306.6, flush with the tab front and clear of the M3 screw hole at Y 308.5
        m -= cyl_z(DOWEL_D, PL_Z1 - 0.1, PL_Z1 + 11.1, xx, DOWEL_Y)
    for xx in CRADLE_TIE_X:
        m -= tear_y(M3T, H_Y1 - 0.01, H_Y1 + 6.0, xx, CRADLE_TIE_Z)
    m -= prism_yz([(315.0, PL_Z1 - 1.0), (345.0, PL_Z1 - 1.0), (345.0, 186.5), (330.0, 201.5), (315.0, 186.5)], XC + 17.5, xr1 + 1.0)   # Rev 3.3h: pointed-arch portal (45 deg roof) in the right cheek over the flipped r3_08e (X 166..172, Y 316..344, Z 167..186); roof start raised 185.8 to 186.5 for >= 1.0 mm clearance
    return m

# ================= 09 lower under-pass arm, 09b pulley, 09d flange =================
def build_09():
    xl = lambda a: XC + a
    plate = prism_yz([(Y_BRG_F, J_Z0), (STEM_Y0, J_Z0), (STEM_Y0, 27.5), (Y_BRG_F, 27.5)], xl(-10.0), xl(-5.3))
    plate += cyl_x(20.0, xl(-10.0), xl(-5.3), Y_BRG_F, Z_BRG_F)
    rib = box(xl(-10), xl(10), Y_BRG_F, STEM_Y0, 1.5, 4.0)
    rail = box(xl(7.5), xl(10), Y_BRG_F, STEM_Y0, 1.5, 8.0)           # Rev 3: stiffening rail (U-channel) along the deepened under-pass
    stem = box(xl(-10), xl(10), STEM_Y0, STEM_Y1, J_Z0, ARCH_Z1)
    ribs = box(xl(-10), xl(-5.0), STEM_Y0 - 4, STEM_Y0, 20, ARCH_Z1) + box(xl(5.0), xl(10), STEM_Y0 - 4, STEM_Y0, 28, ARCH_Z1)   # Rev 3.3e: edge ribs run up to the top of the arch (no 104..106 neck)
    arch = box(xl(-10), xl(10), STEM_Y0, H_Y0, ARCH_Z0, ARCH_Z1)
    flange = box(xl(-10), xl(10), H_Y0 - 8.0, H_Y0, ARCH_Z0, 156.0)
    fair = box(xl(-6), xl(6), STEM_Y0 - 5.2, STEM_Y0, ARCH_Z0, ARCH_Z1)
    m = plate + rib + rail + stem + ribs + arch + flange + fair
    CH = 2.4                                                              # Rev 3.3e: 45 deg fillet-chamfer where the arch underside meets the stem rear face (0.8 mm above the v4 rim top Z 102.8 at its lowest point)
    m += prism_yz([(STEM_Y1 - 0.01, ARCH_Z0 + 0.01), (STEM_Y1 + CH, ARCH_Z0 + 0.01), (STEM_Y1 - 0.01, ARCH_Z0 - CH)], xl(-10), xl(10))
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
    # Rev 3.5: cheek lip over the ceramic outer race (bearing OD r 11.0), ID r 11.5 (0.5 radial clearance), reaching 3.0 mm past the
    # flange inner face, leaving a 1.0 mm wire channel at X 149.5..150.5. Lip points up in print (+Z), no supports.
    d += Manifold.cylinder(3.0, 13.0, 13.0, SEG).translate([0, 0, 1.5]) - Manifold.cylinder(3.2, 11.5, 11.5, SEG).translate([0, 0, 1.4])
    d -= Manifold.cylinder(6, 4.2, 4.2, SEG).translate([0, 0, -1])
    return d

# ================= 10 worm gearmotor take-up bracket =================
TK_BOLT_PTS = ((XC - 21.0, H_Y0 - 4.0), (XC - 16.0, H_Y0 - 4.0))
# ---- Rev 3.5: r3_10 for the 5840-31ZY rotated 90 deg so the motor cylinder points straight UP ----
# Shaft axis stays along X at (TK_Y, TK_Z). Gearbox 58 tall (Z), 39.5 along Y, 26.7 along X; mounting-boss plane on +X at X = TKM_XF.
TKM_XF = 134.0                      # mounting-boss contact plane
TKM_XP1 = 139.6                     # plate +X face (5.6 mm plate)
# Rev 3.5e: r3_10 mounting foot bolted to the r3_08 hanger plate front face (Y 292) with 2 x M3 x 20 through bolts, nuts on the hanger back (Y 300)
TK_MOUNT_X = (146.0, 154.5)
TK_MOUNT_Z = 178.0
TK_FOOT_Y0 = 284.5                  # foot 7.5 thick in Y
TK_FOOT_X1 = 158.5
TK_FOOT_Z0, TK_FOOT_Z1 = 172.5, 183.5
def build_10():
    """Rev 3.5e take-up bracket for the upright 5840-31ZY (motor cylinder up, Z 188..250, passing through a side notch in r3_08d).
    Vertical side plate X 134.0..139.6 (motor mounting face on -X), Y 240..292, Z 123..188. Rev 3.5e: the old thin top lip
    (X 110..139.6, Y 287.3..292, Z 182..188, screwed up into r3_08d) is replaced by a 7.5 mm thick mounting foot on the +X side of the plate,
    X 134..158.5, Y 284.5..292, Z 172.5..183.5, flush on the r3_08 hanger front face, with 2 x dia 3.4 at X 143.5 / 153.5, Z 178 and a 45 deg
    gusset under the foot down to Z 165 (clear of the take-up spool, top Z 164). 4 x M4 clearance dia 4.3 on the 40 x 28 pattern with round
    dia 8.4 x 2.5 counterbores on the +X face for M4 button heads (were hex nut pockets AF 7.4); dia 18 shaft / bearing-boss clearance.
    Prints with the +X face on the bed (xface_r)."""
    m = box(TKM_XF, TKM_XP1, 240.0, 292.0, 123.0, ARM_Z0)
    m += box(TKM_XF, TK_FOOT_X1, TK_FOOT_Y0, 292.0, TK_FOOT_Z0, TK_FOOT_Z1)
    # 45 deg gusset under the foot, X 144.5..152.0 (right of the left cradle tie screw head X 140.1..142.9, Z up to 171.4), down to Z 165.0 (1.0 above the spool top Z 164)
    m += prism_xz([(144.5, TK_FOOT_Z0 - 7.5), (144.5, TK_FOOT_Z0 + 0.01), (152.0, TK_FOOT_Z0 + 0.01)], TK_FOOT_Y0, 292.0)
    for xx in TK_MOUNT_X:
        m -= tear_y(M3, TK_FOOT_Y0 - 1, 293.0, xx, TK_MOUNT_Z, 1.0, 0.0)    # Rev 3.5e xface print: print-up is +X
    m -= cyl_x(18.0, TKM_XF - 1, TKM_XP1 + 1, TK_Y, TK_Z)
    for dy in (-14.0, 14.0):
        for dz in (-11.0, 29.0):
            m -= cyl_x(4.3, TKM_XF - 1, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz)
            m -= cyl_x(8.4, TKM_XP1 - 2.5, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz)
    m -= wire_fan(True, mx=3.0, mz=3.0)          # supply-wire fan relief, gable roof for print-up +X
    return m

def build_15():
    """Uno + CNC shield tray: 86 x 70 x 4 plate on the bench, 4 bosses (d7 x 7 high, M3 self-tap), 4 corner mounting holes. Prints flat, no supports."""
    t = TRAY
    m = box(t["x0"], t["x1"], t["y0"], t["y1"], t["z0"], t["z1"])
    for hx, hy in UNO_HOLES:
        x, y = UNO_X0 + hx, UNO_Y0 + hy
        m += cyl_z(7.0, t["z1"] - 0.2, UNO_Z0, x, y)
        m -= cyl_z(2.75, UNO_Z0 - 6.0, UNO_Z0 + 0.1, x, y)   # Rev 3.4: 2.75 pilot for M3x4 self-thread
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

import rev33_parts as R33
import motor_mounts33 as MM
LOCAL07B = ("r3_07b_edge_clamp_bar_x2.stl", build_07b, "flat", 2)
LOCAL07C = ("r3_07c_small_part_crossbar_x1.stl", build_07c, "flat", 1)
# ================= 16 resistor hold-down clip (Rev 3.4) =================
def build_16():
    """Rev 3.4 ABS hold-down clip for the square RX24 on the rear-left corner of bar_Rr.
    Strap over the resistor top (Z 35..38), bolted at X 45 into the bar_Rr top T-slot; rear leg hooks into the rear side slot,
    front leg (X 21..26, past the end of bar_L) hooks into the front side slot. Prints strap-top down? -> flat, top face on bed."""
    m = box(-27.0, 40.0, 323.5, 336.5, 35.0, 38.0)
    m += box(38.0, 52.0, 323.5, 336.5, 20.0, 38.0)
    m -= box(38.0, 40.0, 323.0, 337.0, 20.0, 27.0)
    m -= cyl_z(3.4, 19.0, 39.0, 45.0, 330.0)
    m -= cyl_z(6.2, 35.0, 39.0, 45.0, 330.0)
    m += box(5.0, 12.0, 340.2, 343.7, 8.0, 38.0)
    m += box(5.0, 12.0, 338.4, 340.2, 8.0, 11.5)
    m += box(5.0, 12.0, 330.0, 343.7, 35.0, 38.0)
    m += box(21.0, 26.0, 316.3, 319.8, 8.0, 38.0)
    m += box(21.0, 26.0, 319.8, 321.6, 8.0, 11.5)
    m += box(21.0, 26.0, 316.3, 330.0, 35.0, 38.0)
    return m

PARTS = [
    ("r3_03x_x_motor_mount_x1.stl",                  MM.build_03x, "xface", 1),
    ("r3_03y_y_motor_mount_x1.stl",                  MM.build_03y, "yfront", 1),
    ("r3_04y_y_rear_end_block_trimmed_x1.stl",       build_04y, "auto", 1),
    ("r3_05_y_left_riser_bridge_x1.stl",             build_05, "yfront", 1),
    ("r3_05b_y_nut_tower_x1.stl",                    build_05b, "xface", 1),
    ("r3_06_y_right_roller_yoke_riser_bridge_x1.stl", build_06, "yfront", 1),
    ("r3_07_stationary_u_table_x1.stl",              build_07, "flat", 1),
    LOCAL07B, LOCAL07C,
    ("r3_08_moving_c_frame_carriage_x1.stl",         build_08, "xface", 1),
    ("r3_08c_upper_nozzle_holder_x1.stl",            build_08c, "xface", 1),
    ("r3_08d_upper_arm_x1.stl",                      build_08d, "yrear", 1),
    ("r3_08e_x_nut_tower_x1.stl",                    build_08e, "yfront", 1),
    ("r3_09_lower_underpass_arm_x1.stl",             build_09, "xface", 1),
    ("r3_08f_spool_cradle_x1.stl",                  build_08f, "flat", 1),
    ("r3_09b_rear_abs_pulley_x2.stl",                build_09b, "flat", 2),
    ("r3_09d_ceramic_retainer_flange_x2.stl",        build_09d, "flat", 2),
    ("r3_10_worm_takeup_bracket_x1.stl",             build_10, "xface", 1),
    ("r3_11_power_box_base_x1.stl",                 R33.build_11, "yfront", 1),
    ("r3_12_power_box_lid_x1.stl",                  R33.build_12, "yrear", 1),
    ("r3_13_logic_box_base_x1.stl",                 R33.build_13, "yfront", 1),
    ("r3_14_logic_box_lid_x1.stl",                  R33.build_14, "yrear", 1),
    ("r3_15a_uno_enclosure_base_x1.stl",            R33.build_15a, "flat", 1),
    ("r3_15b_uno_enclosure_lid_x1.stl",             R33.build_15b, "upside", 1),
    ("r3_16_resistor_clip_x1.stl",                  build_16, "upside", 1),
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
        if name.startswith(("r3_05_", "r3_05b_")):
            m = m.mirror([1, 0, 0]).translate([300.0, 0, 0])   # Rev 3.4 Option 2: mirrored left-right (scene places it by the same mirror)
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
