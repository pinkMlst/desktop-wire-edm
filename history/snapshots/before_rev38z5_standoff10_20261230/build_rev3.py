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
CN_AF = 5.80        # Rev 3.6: slot width across flats (calibrated on FT-5 Hyper PLA coupon for 5.43 AF / 6.27 AC M3 nuts)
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
    #  () Option 2: stiffen the drop leg where most of the flexion happens. Built on y0..y1 (front face cy-22) so no sliver is left.
    # 3.0 mm uniform thickening on the upper drop leg, pre X lx1..lx1+3 (63.2..66.2, post-mirror X 233.8..236.8): 7 -> 10 mm thick, Z 59..118,
    # 45 deg taper Z 56..59 so the bottom stays 15 mm above the U-table top Z 41 (side T-slot bolts and clamps)
    y0, y1 = cy - 22.0, cy + 24.0
    m += prism_xz([(lx1, 56.0), (lx1 + 3.0, 59.0), (lx1 + 3.0, 118.0), (lx1, 118.0)], y0, y1)
    # 3.0 mm 45 deg top inside arch haunches, Z 103..106 (above tank rim top Z 102.8)
    m += prism_xz([(30.5, 106.0), (30.5, 103.0), (33.5, 106.0)], y0, y1)                 # outer riser inside corner
    m += prism_xz([(TB_X0, 106.0), (TB_X0, 103.0), (TB_X0 - 3.0, 106.0)], y0, y1)       # drop leg inside corner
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
M8_06 = 8.35          # : r3_06 axle bores opened from dia 8.20 (global M8) to dia 8.35 slip fit (local only)
CHEEK_Z0_06 = 22.0     # : both clevis cheeks trimmed up from Z 8.0 to Z 22.0 (2.0 mm clear above bar top Z 20.0)
AX_Z_06 = 29.88        #  (): V-slot drop: centered 7.07 wide 608ZZ drops 1.12 into the 9.32 mm V taper, axle 31.0 -> 29.88
BR_TOP_06 = 118.0     # : top bridge kept at Z 118 (12 mm); raising it to 120 deepened the pre-existing r3_10 / r3_08c overlap at the extreme rear + left corner
def build_06():
    """ redesign (built in pre-mirror coords; scene mirrors X -> 300 - X onto bar_L). Prints yfront, support-free:
    every added feature is an X-Z profile extruded uniformly along Y.
    - clevis cheeks Z 22.0..49 (no contact with bar_L sides); M8 axle bores at Z 29.88 (bearing seated 1.12 into the V-slot); clevis inner gap unchanged (inner faces pre X 279.4 / 300.6)
    - outer riser moved outboard onto the inner clevis cheek, pre X 271.4..279.4 (post X 20.6..28.6, 8.0 thick):
      removes the S-bend shelf, opens the tank-rim slot to 27.6 mm (post X 28.6..56.2)
    - 45 deg outboard gusset from the clevis roof (Z 49) up the riser outboard face to Z 70.2, pre X 279.4..300.6
    - 45 deg haunches (3.0 mm) at both top inside corners of the inverted-U arch, Z 103..106 (above rim top 102.8)
    - 45 deg lead-in chamfers at the slot entry: riser bottom (2.5 mm) and captive-pad bottom (1.5 mm, below nut slots Z 44)
    - top bridge Z 106..118 (unchanged); M8 bores dia 8.35; captive-nut slots and U-table leg seat unchanged"""
    cy = CY0
    o = XR - 330.0                                            # Rev 2/3L yoke was built around bar_R centre X 330
    rl0 = TB_X1 - LEG_W                                       # 236.8
    RS0, RS1 = 271.4, 279.4                                   # new outer riser (post X 20.6..28.6)
    y0, y1 = cy - 30.0, cy + 30.0
    m = box(RS0, 347.2 + o, y0, y1, 43, 49)                    # clevis roof (no inboard shelf any more)
    m += box(312.8 + o, 319.4 + o, y0, y1, CHEEK_Z0_06, 49)    # inner clevis cheek
    m += box(340.6 + o, 347.2 + o, y0, y1, CHEEK_Z0_06, 49)    # outer clevis cheek
    m += box(RS0, RS1, y0, y1, 43, BR_TOP_06)                  # outer riser on the inner clevis cheek
    m += box(rl0, RS1, y0, y1, 106, BR_TOP_06)                 # top bridge, 12 mm thick
    m += box(rl0, TB_X1, y0, y1, 41, BR_TOP_06)                # U-table leg (unchanged footprint)
    # outboard 45 deg gusset: roof top Z 49 across the clevis up to Z 70.2 on the riser outboard face
    m += prism_xz([(RS1, 49.0), (300.6, 49.0), (RS1, 49.0 + (300.6 - RS1))], y0, y1)
    # top inside corner haunches, 3.0 mm, Z 103..106
    m += prism_xz([(RS0, 106.0), (RS0, 103.0), (RS0 - 3.0, 106.0)], y0, y1)
    m += prism_xz([(TB_X1, 106.0), (TB_X1, 103.0), (TB_X1 + 3.0, 106.0)], y0, y1)
    #  () Option 1: front bore (dy -20) round dia 8.35; rear bore (dy +20) 1.0 mm vertical stadium slot,
    # 8.35 wide in Y x 9.35 tall in Z (cylinders at Z 29.38 / 30.38), so the rear axle can float vertically while the front locates it
    m -= cyl_x(M8_06, 311 + o, 349 + o, cy - 20.0, AX_Z_06)
    yr = cy + 20.0
    m -= cyl_x(M8_06, 311 + o, 349 + o, yr, AX_Z_06 - 0.5)
    m -= cyl_x(M8_06, 311 + o, 349 + o, yr, AX_Z_06 + 0.5)
    m -= box(311 + o, 349 + o, yr - M8_06 / 2, yr + M8_06 / 2, AX_Z_06 - 0.5, AX_Z_06 + 0.5)
    m = captive_leg(m, cy, TB_X1, rl0, +1.0, y0, y1)   # Rev 3.5c captive nuts (outboard = +X before the scene mirror), 5.80 mm slots unchanged
    # lead-in chamfers at the slot entry (after captive_leg so the pad is included)
    m -= prism_xz([(RS0 - 0.1, 42.9), (RS0 - 0.1, 45.5), (RS0 + 2.5, 42.9)], y0 - 1, y1 + 1)          # riser bottom, 2.5 mm
    pad_out = TB_X1 + CN_PAD                                                                          # 246.3, slot-facing pad face
    m -= prism_xz([(pad_out + 0.1, 40.9), (pad_out + 0.1, 42.5), (pad_out - 1.5, 40.9)], y0 - 1, y1 + 1)  # pad bottom, 1.5 mm
    return m

# ================= 07 stationary 3-sided U table =================
# ---- Rev 3.6d: true 2020 M3 T-nut slots (slide-in T-nuts) replace the narrow hex-nut slots (3.4 mouth / 6.0 channel, open bottom) ----
TN_MOUTH = 6.3        # top mouth width (T-nut neck 6.0)
TN_CHAN = 11.2        # bottom channel width (T-nut base ~10 wide)
TN_FLOOR = 1.8        # solid floor under the channel (closed bottom, Z 33.0..34.8)
TN_CHAN_H = 4.2       # channel depth / height (Z 34.8..39.0); lips Z 39.0..41.0 = 2.0 thick
TN_POCK = 11.2        # top drop-in loading pocket, 11.2 x 11.2, at one end of every slot (slide-in T-nuts cannot twist in)
TN_WALL = 3.0         # minimum wall beside the 11.2 channel
TN_Z0 = LZ0 + TN_FLOOR                 # 34.8 channel floor
TN_Z1 = LZ0 + TN_FLOOR + TN_CHAN_H     # 39.0 channel roof / lip underside
SIDE_BAR_W_36D = 20.1    # side bars thickened inward: left X 56.2..76.3, right X 223.7..243.8 (outer wall 5.9, inner wall 3.0)
FRONT_BAR_T_36D = 17.2   # front bar thickened inward to Y 115.95 (slot centre moved to yt+8.6 so outer wall is 3.0, inner wall 3.0)
FRONT_SLOT_YC = 8.6      # front T-slot centre offset from yt (was 7.0)
def tslot_y(m, xc, y0, y1, pocket_end="lo"):
    """slot running along Y; pocket_end = which end gets the 11.2 x 11.2 top drop-in pocket"""
    m -= box(xc - TN_CHAN / 2, xc + TN_CHAN / 2, y0, y1, TN_Z0, TN_Z1)
    m -= box(xc - TN_MOUTH / 2, xc + TN_MOUTH / 2, y0, y1, TN_Z1 - 0.01, LZ1 + 1)
    p0, p1 = (y0, y0 + TN_POCK) if pocket_end == "lo" else (y1 - TN_POCK, y1)
    m -= box(xc - TN_CHAN / 2, xc + TN_CHAN / 2, p0, p1, TN_Z0, LZ1 + 1)
    return m
def tslot_x(m, yc, x0, x1, pocket_end="lo"):
    """slot running along X; pocket_end = which end gets the 11.2 x 11.2 top drop-in pocket"""
    m -= box(x0, x1, yc - TN_CHAN / 2, yc + TN_CHAN / 2, TN_Z0, TN_Z1)
    m -= box(x0, x1, yc - TN_MOUTH / 2, yc + TN_MOUTH / 2, TN_Z1 - 0.01, LZ1 + 1)
    p0, p1 = (x0, x0 + TN_POCK) if pocket_end == "lo" else (x1 - TN_POCK, x1)
    m -= box(p0, p1, yc - TN_CHAN / 2, yc + TN_CHAN / 2, TN_Z0, LZ1 + 1)
    return m
SIDE_SLOT_X = (TB_X0 + LEG_W + 4.5, TB_X1 - LEG_W - 4.5)      # side T-slot centres (inboard of the leg screws)
FRONT_SLOTS = ((61.0, 102.5), (106.5, 148.0), (152.0, 193.5), (197.5, 239.0))
# drop-in pocket ends: side slots load at their front (-Y) end; front slots 1 and 4 load at their inner ends (away from the r3_07b clamps at X 68.2 / 231.8)
FRONT_POCKET_ENDS = ("hi", "lo", "lo", "lo")
def build_07():
    yt = YT_NOM
    m = box(TB_X0, TB_X0 + SIDE_BAR_W_36D, yt, yt + SIDE_BAR_L, LZ0, LZ1) + box(TB_X1 - SIDE_BAR_W_36D, TB_X1, yt, yt + SIDE_BAR_L, LZ0, LZ1)
    m += box(TB_X0, TB_X1, yt, yt + FRONT_BAR_T_36D, LZ0, LZ1)
    for xc in SIDE_SLOT_X:
        m = tslot_y(m, xc, yt + 22, yt + 46, "lo")
        m = tslot_y(m, xc, yt + 50, yt + 74, "lo")
    for (x0, x1), pe in zip(FRONT_SLOTS, FRONT_POCKET_ENDS):
        m = tslot_x(m, yt + FRONT_SLOT_YC, x0, x1, pe)
    cb = lambda m_, x, y: m_ - cyl_z(M3, LZ0 - 1, LZ1 + 1, x, y) - cyl_z(6.5, LZ0 - 1, LZ0 + 2.0, x, y)
    for dy in (-16.0, 16.0):
        m = cb(m, TB_X0 + LEG_W / 2, CY0 + dy + (yt - YT_NOM))
        m = cb(m, TB_X1 - LEG_W / 2, CY0 + dy + (yt - YT_NOM))
    return m

def build_07b():
    """strap clamp, local frame: heel y=0 (jack screw), toe y=24 (rests on part top), bottom z=0"""
    h = CL_W / 2
    m = box(-h, h, 0, 24, 0, 6)
    m -= box(-1.7, 1.7, 5.0, 11.4, -1, 7)                     # M3 slot (Rev 3.6d: extended to local y 11.4 so the screw can sit on the new front T-slot centre yt+8.6 = local 9.1)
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
HANGER_ROWS = ((16.0, 206.0), (16.0, 218.0))                  # Rev 3.6g: 4 x M3x14 upper-arm flange bolts (194 wire-tunnel row eliminated)
P09_BOLT_Z = (115.0, 146.0)                                   # Rev 3.6g: lower bolt shifted 126->115 so lowered bottom-rear M4 (Z=125) clears cleanly
TK_BOLTS_36G = ((133.0, 182.0), (167.0, 182.0), (167.0, 144.0))  # Rev 3.6g: 3 x M3x12 (left-top added after lowering r3_10 by 14 mm)
# Rev 3.6: vertical CRADLE_SCREWS removed completely (r3_08f locates on 2 x 4.99x16 steel dowels + clamps via 2 x M3x20 horizontal tie bolts into 5.80 mm captive nuts in r3_08f)
DOWEL_D_08 = 5.30                                                   # Rev 3.8: +0.30 mm over 5.0 mm dowel for FT-5 Hyper PLA glue fit
DOWEL_D_08F = 5.30                                                  # Rev 3.8: +0.30 mm over 5.0 mm dowel for FT-5 Hyper PLA slip fit
DOWEL_SLOT_W_08F = 5.60                                             # : open dowel slots widened from 5.30 (dowels only constrain)
DOWEL_SLOT_CHAMFER_08F = 0.8                                        # : 45 deg lead-in chamfer at each slot mouth
CRADLE_HALF_W_130C = 31.5                                           # : r3_08f outer half-width (was 24.0); inner gap 51.0 mm for the 45 mm spool
DOWEL_Y = 303.5
CRADLE_TIE_X = ()                                 # Rev 3.6: horizontal M3x20 from hanger front into 5.80 mm captive nuts in r3_08f (clears r3_10 plate X=139.6)
CRADLE_TIE_Z = 170.8
# Rev 3.8 (): r3_08f held by 2 dowels + 1 rear-center vertical M3x12 into a rear-entry captive nut in the r3_08 saddle tail
TAIL_Y1_116 = 354.0            # r3_08 rear saddle tail extended from Y 349 to Y 354
CRADLE_RB_Y_116 = 349.0        # rear-center bolt axis Y (centre of r3_08f rear crossbar Y 346..352)
CRADLE_RB_SLOT_Y0_116 = 345.4  # closed front end of the captive-nut slot
CRADLE_RB_SLOT_Z0_116 = 161.2  # slot floor; slot top Z 164.0 -> 3.0 mm web up to saddle top Z 167
CRADLE_RB_BAR_H_116 = 6.0      # r3_08f rear crossbar height (was 8.0) so an M3x12 passes the 2.4 mm nut
WIRE_HOLE_D_116 = 32.5
WIRE_HOLE_Z_116 = 194.2
def hexprism_y(af, y0, y1, x=0.0, z=0.0):
    """Hex prism along Y with apexes pointing +X/-X (60 deg self-supporting roof when +X is print-up)."""
    R = af / math.sqrt(3.0)
    pts = [(x + R * math.cos(math.radians(60 * i)), z + R * math.sin(math.radians(60 * i))) for i in range(6)]
    return prism_xz(pts, y0, y1)
# Rev 3.8 : r3_08 gussets + stadium wire window
WIN_Z0_118 = 183.5             # flat bottom = top of r3_10 rear flange (TK_FL_Z1)
WIN_Z1_118 = 200.6            # flat top = underside of r3_08d rear flange (z_bot_rear)
UG_X_118 = (XC + 24.0 - 0.01, XC + 24.0 + 12.0)   # upper gusset X 173.99..179: outboard of the +X face, the only printable (xface, +X up) spot clear of r3_08f
UG_RUN_118 = 12.0             # upper gusset run along saddle top from Y 300
UG_RISE_118 = 12.0            # upper gusset rise up hanger rear face from Z 167
LG_X_118 = ((XC - 24.0, XC - 15.0),)   # lower gusset rib X 126..135 (left, gear-motor side, starts on the xface bed); a right rib would be a ceiling in xface
def build_08():
    x0, x1 = XC - 24, XC + 24
    m = box(x0, x1, H_Y0, TAIL_Y1_116, PL_Z0, PL_Z1)                   # saddle plate over the MGN12H block; Rev 3.8 rear tail extended Y 349 -> 354 for the rear-center cradle bolt
    m += box(x0, x1, YB - 19, YB - 14, 149.5, PL_Z0) + prism_xz([(XC - 24, PL_Z0 + 0.01), (XC + 24, PL_Z0 + 0.01), (XC + 12.5, 149.5), (XC - 12.5, 149.5)], YB + 14, TAIL_Y1_116)  # wrap-around skirts (rear one has 45 deg ends so it prints without a cantilever)
    m += box(x0, x1, H_Y0, H_Y1, H_Z0, H_Z1)                            # hanger plate (J-arm + upper arm bolt to its front)
    m += box(x0, x1, H_Y1 - 0.01, YB - 14, 149.5, PL_Z0 + 0.01)         # Rev 3.3e: solid saddle-to-hanger block (replaces the 45 deg gusset and its V notch)
    for xx in (XC - 10, XC + 10):
        for yy in (YB - 10, YB + 10):
            m -= tear_z(M3, PL_Z0 - 1, PL_Z1 + 1, xx, yy)
    m -= box(XC + 22.0, XC + 24.1, YB - 16.0, YB + 16.0, 149.4, PL_Z1 + 0.1)   # Rev 3.3f: right edge notched to XC+22 so the flipped r3_08e is flush and the brass nut hangs in open air; no flange pocket
    for z in P09_BOLT_Z:
        m -= tear_y(CN_BORE, H_Y0 - 1, H_Y1 + 1, XC, z)                 # Rev 3.6g: 3.3 mm through-bores; 2 x M3x14/16 enter from hanger rear (Y 300) into 5.80 mm captive nuts in r3_09
    m -= cyl_y(WIRE_HOLE_D_116, H_Y0 - 1, H_Y1 + 1, XC, WIRE_HOLE_Z_116, 96) ^ box(XC - 20.0, XC + 20.0, H_Y0 - 1, H_Y1 + 1, WIN_Z0_118, WIN_Z1_118)   # Rev 3.8 : stadium window, dia 32.5 round sides, flat top Z 200.6 (r3_08d rear underside) and flat bottom Z 183.5 (r3_10 flange top)
    for dx, z in HANGER_ROWS:
        for xx in (XC - dx, XC + dx):
            m -= tear_y(CN_BORE, H_Y0 - 1, H_Y1 + 1, xx, z)             # Rev 3.6: 3.3 mm through-bores; 6 x M3x16 enter from hanger rear (Y 300) into 5.80 mm captive nuts in r3_08d
    for xx in (XC - 13.0, XC + 13.0):
        m -= tear_z(DOWEL_D_08, PL_Z1 - 5.0, PL_Z1 + 0.1, xx, DOWEL_Y)  # Rev 3.6: 4.99 x 16 steel dowel, press/glue fit 5.08 mm, blind 5.0 deep (1.0 floor over MGN12H)
    # Rev 3.8: 2 front horizontal cradle tie bores removed (the designer markup). Rear-center vertical M3x12 from r3_08f rear crossbar into a rear-entry captive nut:
    m -= tear_z(M3, 149.0, PL_Z1 + 0.1, XC, CRADLE_RB_Y_116)                                   # dia 3.4 vertical bore, teardrop toward +X (print-up in xface), open through skirt bottom
    m -= box(XC - CN_AF / 2, XC + CN_AF / 2, CRADLE_RB_SLOT_Y0_116, TAIL_Y1_116 + 0.2, CRADLE_RB_SLOT_Z0_116, CRADLE_RB_SLOT_Z0_116 + CN_H)  # 5.80 AF x 2.80 slot, open on rear +Y face
    # Rev 3.6g: r3_10 lowered 14 mm and bolts with 3 x M3x12 at (133,182), (167,182), (167,144) into side-entry 5.80 mm captive-nut slots
    for xx, zz in TK_BOLTS_36G:
        m -= tear_y(CN_BORE, H_Y0 - 1, H_Y1 + 1, xx, zz)                         # 3.3 mm through-bore
        if xx < XC:
            m -= box(XC - 24.2, xx + 3.2, TK_SLOT_Y0_36D, TK_SLOT_Y0_36D + CN_H, zz - CN_AF / 2, zz + CN_AF / 2)  # open on -X edge X 126
        else:
            m -= box(xx - 3.2, XC + 24.2, TK_SLOT_Y0_36D, TK_SLOT_Y0_36D + CN_H, zz - CN_AF / 2, zz + CN_AF / 2)  # open on +X edge X 174
    # Rev 3.8b (the designer): no top rib; full-width (48 mm) straight 45 deg lower gusset under the saddle-to-hanger block,
    # with a 7.5 mm teardrop bolt-head/wrench counterbore at (XC, Z 146) so the r3_09 rear M3 bolt still seats on Y 300.
    m += prism_yz([(H_Y1 - 0.01, 149.5 + 0.01), (311.0, 149.5 + 0.01), (H_Y1 - 0.01, 149.5 - (311.0 - H_Y1))], x0, x1)
    m -= tear_y(7.5, H_Y1, YB - 10.0, XC, max(P09_BOLT_Z))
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
NH_HEAD_RELIEF_Y_125 = 190.4                                              # : column rear face below the shelf set back from Y 192.5 for M3 socket heads on the front bolts
NH_Y_36 = (YW + 24.0, YW + 33.0)                                    # Rev 3.6: (194.0, 203.0), behind r3_08c stem (Y 180..190) for unobstructed M3x16 entry from below
def round_08d_top_36c(m):
    """Rev 3.6c: continuous rounded top on r3_08d, material removed only.
    Behind the Rev 3.6b ellipsoid (Y >= 189) the cross-section morphs from the dome
    equator into a rounded arch, crown following a smooth curve under the existing top.
    Plan convex corners are rounded R3, except the rear mating-face corners, which stay
    square so the yrear print gets no new rearward overhang. The left notch rear concave
    corner is rounded R3. The notch top rim is filleted R3.2 tangent to the sloped top.
    """
    from manifold3d import OpType
    from shapely.geometry import Polygon, Point
    from shapely.geometry import box as sbox

    def sm(t):
        t = np.clip(t, 0, 1)
        return t * t * (3 - 2 * t)

    def ss(t):
        t = np.clip(t, 0, 1)
        return t * t * t * (t * (t * 6 - 15) + 10)

    ys_c = np.linspace(189.0, 292.0, 12000)
    slope = np.empty_like(ys_c)
    y1, y2, y3, smid = 196.0, 212.0, 230.0, 0.80
    for i, yy in enumerate(ys_c):
        if yy <= y1:
            slope[i] = smid * sm((yy - 189.0) / (y1 - 189.0))
        elif yy <= y2:
            slope[i] = smid
        elif yy <= y3:
            slope[i] = smid * (1 - sm((yy - y2) / (y3 - y2)))
        else:
            slope[i] = 0.0
    cz = 205.15 + np.concatenate([[0.0], np.cumsum((slope[1:] + slope[:-1]) / 2 * np.diff(ys_c))])

    def crown(y):
        return float(np.interp(y, ys_c, cz))

    def half_w(y):
        if y <= 205.0:
            return 12.0
        if y <= 213.0:
            return 12.0 + (y - 205.0)
        if y <= 284.0:
            return 20.0
        return 24.0

    def n_of(y):
        if y <= 189.0:
            return 2.0
        if y < 189.45:
            return 2.0 + 4.0 * ((y - 189.0) / 0.45)
        if y < 208.0:
            return 6.0 + 4.0 * ss((y - 189.45) / (208.0 - 189.45))
        return 10.0

    def w_arch(y):
        if y <= 200.0:
            return 0.0
        if y >= 216.0:
            return 1.0
        return float(sm((y - 200.0) / 16.0))

    def profile_z(x, y):
        a = half_w(y)
        cr = crown(y)
        b = cr - 188.0
        u = np.minimum(np.abs(x) / a, 1.0)
        n = n_of(y)
        zs = 188.0 + b * np.maximum(1 - u ** n, 0) ** (1.0 / n)
        za = (cr - 5.0) + 5.0 * np.sqrt(np.maximum(1 - u ** 2, 0))
        w = w_arch(y)
        return (1 - w) * zs + w * za

    def section(y, npts=120):
        a = half_w(y)
        xs = np.linspace(-a, a, npts)
        zs = profile_z(xs, y)
        pts = [(XC - a, 170.0)]
        for x, z in zip(xs, zs):
            pts.append((XC + x, float(z)))
        pts.append((XC + a, 170.0))
        out = []
        for p in pts:
            if not out or abs(p[0] - out[-1][0]) > 1e-7 or abs(p[1] - out[-1][1]) > 1e-7:
                out.append(p)
        return out

    def slab(poly, y):
        cs = CrossSection([_ccw(poly)])
        return Manifold.extrude(cs, 0.02).rotate([-90, 0, 0]).scale([1, 1, -1]).translate([0, y, 0])

    ys = list(np.arange(189.0, 292.0, 0.15))
    ys.append(292.0)
    slabs = [slab(section(float(y)), float(y)) for y in ys]
    parts = [Manifold.batch_hull([a, b]) for a, b in zip(slabs[:-1], slabs[1:])]
    keep = Manifold.batch_boolean(parts, OpType.Add)
    zone = box(100, 200, 189.0, 293, 150, 260)
    d = (m ^ zone ^ keep) + (m - zone)

    foot = [(126, 292), (126, 284.2), (135.8, 284.2), (135.8, 250.2), (130, 244.5), (130, 213), (138, 205), (138, 179.5), (162, 179.5), (162, 189), (162, 205), (170, 213), (170, 284), (174, 284), (174, 292)]
    P = Polygon(foot)
    R = P.buffer(-3.0, join_style=1, quad_segs=24).buffer(3.0, join_style=1, quad_segs=24)
    R = R.union(P.intersection(sbox(124, 288.6, 131, 293))).union(P.intersection(sbox(169, 288.6, 176, 293)))
    rc = 3.0
    left = sbox(135.8 - rc, 284.2, 135.8, 284.2 + rc).difference(Point(135.8 - rc, 284.2 + rc).buffer(rc, quad_segs=48))
    R2 = R.difference(left).intersection(P).buffer(0)
    prism = Manifold.extrude(CrossSection([_ccw(list(R2.exterior.coords))]), 80).translate([0, 0, 170])
    d = d ^ prism

    rr = 3.2
    cx = 135.8 + rr
    cz0 = 224.29
    sq = sbox(135.8 - 0.3, cz0, 138.7, 232.0)
    circ = Point(cx, cz0).buffer(rr, quad_segs=48)
    cut = sq.difference(circ)
    pr = Manifold.extrude(CrossSection([_ccw(list(cut.exterior.coords))]), 36.5).rotate([-90, 0, 0]).scale([1, 1, -1]).translate([0, 249.6, 0])
    d = d - pr
    return d



def round_08d_profile_36e(m):
    """Rev 3.6e: carry the Rev 3.6b nose ellipse back along the upper arm, material removed only.
    Cross-section behind Y 189 is an elliptical arch of the nose aspect ratio 17.15/12, scaled with the
    plan half-width. Where the nose captive-nut slots need side walls, the arch starts on vertical sides
    at Z 197.4 and keeps the nose crown Z 205.15. Past the slots the sides drop to the full nose ellipse.
    Before the rear flange the arch rises so the rear captive-nut slots keep >= 2.0 mm wall; the rear
    flange sides stay at Z 223.0 and the crown at Z 224.8. The nose itself (Y < 189) is untouched.
    """
    from manifold3d import OpType
    K = 17.15 / 12.0

    def sm(t):
        t = np.clip(t, 0.0, 1.0)
        return t * t * t * (t * (t * 6 - 15) + 10)

    def half_w(y):
        if y <= 205.0:
            return 12.0
        if y <= 213.0:
            return 12.0 + (y - 205.0)
        if y <= 284.0:
            return 20.0
        return 24.0

    def params(y):
        a = half_w(y)
        h_ell = 188.0
        c_ell = 188.0 + K * a
        h_nose, c_nose = 197.4, 205.15
        h_rear, c_rear = 223.0, 224.8
        if y <= 189.0:
            h, c = h_ell, 205.15
        elif y < 189.15:
            t = sm((y - 189.0) / 0.15)
            h = h_ell + (h_nose - h_ell) * t
            c = 205.15
        elif y < 206.5:
            h, c = h_nose, c_nose
        elif y < 216.0:
            t = sm((y - 206.5) / 9.5)
            h = h_nose + (h_ell - h_nose) * t
            c = c_nose + (c_ell - c_nose) * t
        elif y < 262.0:
            h, c = h_ell, c_ell
        elif y < 285.5:
            t = sm((y - 262.0) / 23.5)
            h = h_ell + (h_rear - h_ell) * t
            c = c_ell + (c_rear - c_ell) * t
        else:
            h, c = h_rear, c_rear
        return a, h, c

    def section(y, n=140):
        a, h, c = params(y)
        th = np.linspace(np.pi, 0, n)
        xs = a * np.cos(th)
        zs = h + (c - h) * np.sin(th)
        pts = [(XC - a, 170.0), (XC - a, h)]
        for x, z in zip(xs, zs):
            pts.append((XC + x, float(z)))
        pts += [(XC + a, h), (XC + a, 170.0)]
        out = []
        for p in pts:
            if not out or abs(p[0] - out[-1][0]) > 1e-7 or abs(p[1] - out[-1][1]) > 1e-7:
                out.append(p)
        return out

    def slab(poly, y):
        cs = CrossSection([_ccw(poly)])
        return Manifold.extrude(cs, 0.02).rotate([-90, 0, 0]).scale([1, 1, -1]).translate([0, y, 0])

    ys = [189.0, 189.03, 189.06, 189.10, 189.15] + list(np.arange(189.3, 292.0, 0.3))
    ys.append(292.0)
    slabs = [slab(section(float(y)), float(y)) for y in ys]
    parts = [Manifold.batch_hull([p, q]) for p, q in zip(slabs[:-1], slabs[1:])]
    keep = Manifold.batch_boolean(parts, OpType.Add)
    zone = box(100, 200, 189.0, 293, 150, 260)
    return (m ^ zone ^ keep) + (m - zone)


YC_NOSE_36G = 192.5                                            # Rev 3.6g: nose semicircle centre (front tip Y=180.5, +0.5 mm clear of F3)

def build_08d():
    """upper arm (Rev 3.6h: straight plan taper each side from the nose to the rear flange, no shoulder step or motor-notch jog; Rev 3.6g: seamless 3-sided revolved nose dome matching vertical-side + elliptical-arch profile, unstepped straight top ramp,
    straight upward bottom taper eliminating hanging rear-bottom & wire-tunnel bolt row, compact M3x14 captive-nut slots; prints yrear, support-free)"""
    from manifold3d import OpType
    c = XC
    yc_nose = YC_NOSE_36G
    h_nose, c_nose = 197.4, 205.15
    h_rear, c_rear = 224.5, 228.0
    z_bot_rear = 200.6

    # 1. Seamless 3-sided front nose dome (Y <= yc_nose): half-revolved exact orange cross-section (r=12 vertical Z 188..197.4 + elliptical arch to Z 205.15)
    n_arc = 48
    ths = np.linspace(0.0, np.pi / 2.0, n_arc)
    rev_pts = [(0.0, ARM_Z0), (12.0, ARM_Z0)]
    for th in ths:
        rev_pts.append((12.0 * math.cos(th), h_nose + (c_nose - h_nose) * math.sin(th)))
    rev_pts[-1] = (0.0, c_nose)
    dome_full = Manifold.revolve(CrossSection([_ccw(rev_pts)]), 128).translate([XC, yc_nose, 0.0])
    dome_front = dome_full ^ box(XC - 15.0, XC + 15.0, yc_nose - 15.0, yc_nose + 0.02, ARM_Z0 - 1.0, c_nose + 1.0)

    # 2. Lofted body (Y = yc_nose .. H_Y0=292): continuous straight top ramp + straight upward bottom taper (207.5..292)
    # Rev 3.6h: one straight plan taper per side from the nose tangents (Y 192.5) to the rear flange front (Y 284.0).
    # Left X 138.0 -> 136.0 (clears the upright motor cylinder, X <= 134.15). Right X 162.0 -> 170.0.
    def x_left(y):
        t = min(max((y - yc_nose) / (284.0 - yc_nose), 0.0), 1.0)
        return 138.0 + (136.0 - 138.0) * t
    def x_right(y):
        t = min(max((y - yc_nose) / (284.0 - yc_nose), 0.0), 1.0)
        return 162.0 + (170.0 - 162.0) * t
    def z_bot(y):
        if y <= 207.5: return ARM_Z0
        return ARM_Z0 + (z_bot_rear - ARM_Z0) * (y - 207.5) / (H_Y0 - 207.5)
    def section(y, n=64):
        t = (y - yc_nose) / (H_Y0 - yc_nose)
        if y < 282.5:
            xl, xr = x_left(y), x_right(y)
        else:
            xl, xr = XC - 24.0, XC + 24.0
        h = h_nose + (h_rear - h_nose) * t
        # Rev 3.6i fix: one straight top ramp from the rear flange (Y 292, Z 228)
        # forward until it is tangent to the front nose crown. Slope 0.225055.
        cr = 228.0 + 0.22505455123546642 * (y - H_Y0)
        zb = z_bot(y)
        mid = 0.5 * (xl + xr)
        half = 0.5 * (xr - xl)
        th = np.linspace(np.pi, 0.0, n)
        xs = mid + half * np.cos(th)
        zs = h + (cr - h) * np.sin(th)
        pts = [(xl, zb), (xl, h)]
        for x, z in zip(xs, zs):
            pts.append((float(x), float(z)))
        pts += [(xr, h), (xr, zb)]
        out = []
        for p in pts:
            if not out or abs(p[0] - out[-1][0]) > 1e-6 or abs(p[1] - out[-1][1]) > 1e-6:
                out.append(p)
        return out
    def slab(poly, y):
        cs = CrossSection([_ccw(poly)])
        return Manifold.extrude(cs, 0.02).rotate([-90, 0, 0]).scale([1, 1, -1]).translate([0, y, 0])

    ys_main = sorted(set([yc_nose, 205.0, 207.5, 213.0, 282.48] + list(np.arange(yc_nose, 282.5, 1.5))))
    slabs_main = [slab(section(float(y)), float(y)) for y in ys_main]
    body_main = Manifold.batch_boolean([Manifold.batch_hull([p, q]) for p, q in zip(slabs_main[:-1], slabs_main[1:])], OpType.Add)

    ys_fl = [282.5, 287.25, H_Y0]
    slabs_fl = [slab(section(float(y)), float(y)) for y in ys_fl]
    body_fl = Manifold.batch_boolean([Manifold.batch_hull([p, q]) for p, q in zip(slabs_fl[:-1], slabs_fl[1:])], OpType.Add)

    m = (dome_front + body_main + body_fl) ^ box(100.0, 200.0, 170.0, H_Y0, ARM_Z0, 235.0)

    # Fill the nose crown from the tangent point Y 188.48 to Y 192.5 up to the straight ramp.
    y_tan = 188.47959472863874
    slope_tan = 0.22505455123546642
    def crown_line(y):
        return 228.0 + slope_tan * (y - H_Y0)
    def cap_section(y, n=48):
        dy = yc_nose - y
        half = math.sqrt(max(0.0, 12.0 * 12.0 - dy * dy))
        xl, xr = XC - half, XC + half
        cr = crown_line(y)
        h = h_nose
        zb = ARM_Z0
        th = np.linspace(np.pi, 0.0, n)
        xs = XC + half * np.cos(th)
        zs = h + (cr - h) * np.sin(th)
        pts = [(xl, zb), (xl, h)]
        for x, z in zip(xs, zs):
            pts.append((float(x), float(z)))
        pts += [(xr, h), (xr, zb)]
        out = []
        for pt in pts:
            if not out or abs(pt[0] - out[-1][0]) > 1e-6 or abs(pt[1] - out[-1][1]) > 1e-6:
                out.append(pt)
        return out
    ys_cap = list(np.linspace(y_tan, yc_nose + 0.02, 10))
    slabs_cap = [slab(cap_section(float(y)), float(y)) for y in ys_cap]
    cap = Manifold.batch_boolean([Manifold.batch_hull([a, b]) for a, b in zip(slabs_cap[:-1], slabs_cap[1:])], OpType.Add)
    m = m + cap

    # Rev 3.6h: left-side motor notch removed; the straight left taper (X 138 -> 136) clears the motor cylinder.

    # Rev 3.8f (): support-free M3 captive-nut slots in yrear (-Y is print-up), tightened to 5.90 mm AF per the designer's coupon check.
    # Local sizing for FT-5 Hyper PLA (5.43 mm AF / 6.27 mm AC / 2.40 mm thick M3 nuts):
    #   ARM_CN_AF = 5.90 mm (+0.10 over 5.80; snug fit per the designer's coupon, 0.37 mm under 6.27 AC so nut locks firmly)
    #   ARM_CN_H  = 3.00 mm (+0.20 over 2.80 for clean slide-in)
    #   ARM_CN_BORE = 3.50 mm (+0.20 over 3.30 so M3 bolts pass straight without drilling)
    # 45 deg gable roofs on all 8 nut slots remove every flat ceiling in yrear so the part prints 100% support-free.
    ARM_CN_AF = 5.90
    ARM_CN_H = 3.00
    ARM_CN_BORE = 3.50
    ARM_CN_DEPTH = 3.40  # past bolt centre (+0.265 mm behind 6.27 mm AC nut corner)
    # Rev 3.8g (): nose slots only. Their across-flats direction is vertical in the yrear print, and with 0.20 mm layers
    # the 5.90 mm nose slots printed 6.00 mm (floor 0.05 lower, roof start 0.05 higher). Nose slots modelled at 5.80 mm AF,
    # centred on the bolt holes, print 5.80 mm (verified in G-code); 5.82..5.90 mm still print 6.00 mm. Rear slots unchanged.
    ARM_CN_AF_NOSE = 5.80
    # Rev 3.8h: with the flat roof the 5.80 mm nose slots printed 5.60 mm (the bridge layer at the roof closed one layer early).
    # Extending only the -Y (print-up) side by 0.10 mm, floor unchanged, makes them print 5.80 mm again. Model AF 5.90, centre 0.05 mm toward -Y.
    ARM_CN_NOSE_ROOF_EXT = 0.10

    # Rear flange (9.5 mm thick, Y 282.5..292.0): 2.4 mm rear wall (Y 289.6..292.0), 3.0 mm flat nut slot (Y 286.6..289.6),
    # 45 deg gable roof rising 2.95 mm to apex Y 283.65 (1.15 mm solid front wall to Y 282.5).
    # M3x14 from r3_08 rear Y=300 reaches Y=286.0 (inside gable where width is 4.70 mm > 3.50 mm bore; no blind ceiling).
    y_r_wall = H_Y0 - 2.40                   # 289.6
    y_r_slot = y_r_wall - ARM_CN_H           # 286.6
    y_r_apex = y_r_slot - ARM_CN_AF / 2.0    # 283.65
    for dx, z in HANGER_ROWS:
        for sgn in (-1.0, 1.0):
            xx = XC + sgn * dx
            m -= cyl_y(ARM_CN_BORE, y_r_slot - 0.1, H_Y0 + 0.5, xx, z)
            x0_s, x1_s = (c - 24.2, xx + ARM_CN_DEPTH) if sgn < 0 else (xx - ARM_CN_DEPTH, c + 24.2)
            rear_prof = [
                (y_r_wall, z - ARM_CN_AF / 2.0),
                (y_r_slot, z - ARM_CN_AF / 2.0),
                (y_r_apex, z),
                (y_r_slot, z + ARM_CN_AF / 2.0),
                (y_r_wall, z + ARM_CN_AF / 2.0),
            ]
            m -= prism_yz(rear_prof, x0_s, x1_s)

    # Nose (Z 188.0..197.4): 2.4 mm floor (Z 188.0..190.4), 3.0 mm nut slot (Z 190.4..193.4).
    # Rev 3.8h (): the designer said the nose slots printed fine without the triangular roof, so the 4 nose slots are flat
    # rectangles again (original pre- shape), AF 5.80. The 3.0 mm flat -Y ceiling bridges in yrear with supports off.
    # The 4 rear slots keep their 45 deg gable roofs.
    # M3x14 from r3_08c bottom Z=180 reaches Z=194.0 (blind teardrop bore top Z=195.0, vertical wall in yrear).
    z_n0 = 190.4
    z_n1 = z_n0 + ARM_CN_H                   # 193.4
    z_nm = 0.5 * (z_n0 + z_n1)               # 191.9
    for y in NH_Y_36:
        for sgn in (-1.0, 1.0):
            xx = XC + sgn * 7.0
            m -= tear_z(ARM_CN_BORE, ARM_Z0 - 0.5, 195.0, xx, y, 0.0, -1.0)
            x0_s, x1_s = (120.0, xx + ARM_CN_DEPTH) if sgn < 0 else (xx - ARM_CN_DEPTH, 180.0)
            nose_prof = [
                (y + ARM_CN_AF_NOSE / 2.0, z_n0),
                (y - ARM_CN_AF_NOSE / 2.0 - ARM_CN_NOSE_ROOF_EXT, z_n0),
                (y - ARM_CN_AF_NOSE / 2.0 - ARM_CN_NOSE_ROOF_EXT, z_n1),
                (y + ARM_CN_AF_NOSE / 2.0, z_n1),
            ]
            m -= prism_yz(nose_prof, x0_s, x1_s)

    m -= wire_fan(False)
    return m

def nozzle_boss(ledge, y0, y1):
    """Rev 3.6g: tight press-fit hex boss for caliper-measured MK8 nozzle (5.98 mm brass hex -> 6.18 mm AF pocket x 3.0 mm deep,
    2.5 mm seat ring below with 6.0 mm cone clearance bore -> 5.5 mm total boss Z 98.0..103.5; leaves full 5.0 mm M6 thread exposed above)."""
    top = ledge + POCKET_D
    bot = ledge - 1.5   # Rev 3.8: 1.5 mm seat ring (Z 98.0..99.5) + 3.0 mm hex pocket (Z 99.5..102.5) = 4.5 mm boss
    b = box(XC - 12, XC + 12, y0, y1, bot, top)
    b -= cyl_z(6.0, bot - 1.0, ledge + 0.01, XC, YW)
    # Hex oriented with apexes along +-X so the +X roof prints at 60 deg self-supporting in xface
    R_hex = POCKET_AF / math.sqrt(3.0)
    hex_pts = [(XC + R_hex * math.cos(math.radians(60 * i)), YW + R_hex * math.sin(math.radians(60 * i))) for i in range(6)]
    b -= Manifold.extrude(CrossSection([hex_pts]), POCKET_D + 1.0).translate([0, 0, ledge])
    return b

def build_08c():
    """Rev 3.6j: nozzle/pulley holder built additively. Solid D-column (R 12.0 semicircle at YC 192.5, Z 98..188),
    top mating shelf matching the r3_08d nose, full-width lower nozzle boss and left pulley cheek both running
    back to Y 192.5 so neither is pinched at the nose tip Y 180.5. Keeps the MK8 press-fit hex pocket,
    convex pulley-ear top arc and concave R 2.5 underside fillet. Prints xface, support-free."""
    import shapely.geometry as sg
    yc = YC_NOSE_36G
    # 1. Solid vertical D-column, Z 98..188, R 12 semicircle for Y <= 192.5
    th = np.linspace(np.pi, 2.0 * np.pi, 129)
    d_pts = [(XC + 12.0 * math.cos(t), yc + 12.0 * math.sin(t)) for t in th]
    dcol = Manifold.extrude(CrossSection([_ccw(d_pts)]), 188.0 - 98.0).translate([0, 0, 98.0])

    # 2. Top mating shelf Z 180..188, X 138..162, Y 192.5..207.5
    shelf = box(XC - 12.0, XC + 12.0, yc, 207.5, ARM_Z0 - 8.0, ARM_Z0)

    # 3. Lower nozzle boss Z 98..103.5, full 24 mm wide, Y 164..192.5, rounded front plan
    boss = nozzle_boss(LEDGE_Z, YW - 6.0, yc)
    yc_nb = 164.0 + 8.0
    cyl_nb = Manifold.cylinder(12.0, 1.0, 1.0, 192).scale([14.4, 8.0, 1.0]).translate([XC, yc_nb, LEDGE_Z - 4.0])
    zone_nb = box(100.0, 200.0, 150.0, 320.0, LEDGE_Z - 3.0, LEDGE_Z + POCKET_D + 0.5)
    keep_nb = cyl_nb + box(100.0, 200.0, yc_nb, 320.0, LEDGE_Z - 5.0, LEDGE_Z + POCKET_D + 2.0)
    boss = (boss ^ zone_nb ^ keep_nb) + (boss - zone_nb)

    # 4. Pulley cheek X 138..147.6, from the R 7.0 rounded pulley nose back to Y 192.5
    # convex top arc from (Y 180.5, Z 188) tangent to the front-top of the R 7 pulley circle
    th_end = math.radians(48.0)
    p3 = np.array([F3_Y - 7.0 * math.sin(th_end), F3_Z + 7.0 * math.cos(th_end)])
    tang = np.array([-math.cos(th_end), -math.sin(th_end)])
    p0 = np.array([180.5, 188.0]); p1 = np.array([177.6, 188.0]); p2 = p3 - tang * 4.2
    ts = np.linspace(0.0, 1.0, 48)
    bez = [tuple((1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t**2*p2 + t**3*p3) for t in ts]
    a_end = math.atan2(p3[1] - F3_Z, p3[0] - F3_Y)
    a_bot = 3.0 * math.pi / 2.0   # bottom of the pulley circle, reached by going forward around the nose
    circ = [(F3_Y + 7.0 * math.cos(a), F3_Z + 7.0 * math.sin(a)) for a in np.linspace(a_end, a_bot, 40)]
    # Rev 3.8w: include the exact front tangent point where the lower cheek begins
    a_circ = list(np.linspace(a_end, a_bot, 40))
    if math.pi not in a_circ:
        a_circ = sorted(a_circ + [math.pi])
    circ = [(F3_Y + 7.0 * math.cos(a), F3_Z + 7.0 * math.sin(a)) for a in a_circ]
    # underside slope (175, 168) -> (181.5, 166.14), then concave R 2.5 fillet tangent to it and to vertical Y 181.5
    s_us = (166.14 - 168.0) / (181.5 - 175.0)
    n_len = math.sqrt(1.0 + s_us * s_us)
    # offset the line downward by 2.5 (normal pointing down is (s_us, -1)/n_len)
    yv = 181.5
    # centre: y = yv - 2.5, and distance to line = 2.5
    ycen = yv - 2.5
    # line: s_us*y - z + (168 - s_us*175) = 0 ; signed distance
    c_line = 168.0 - s_us * 175.0
    # solve zcen so distance below line is 2.5: (s_us*ycen - zcen + c_line)/n_len = 2.5 (positive above? check sign)
    # point below line has smaller z, so s_us*y - z + c > 0 below the line. distance = that / n_len
    zcen = s_us * ycen + c_line - 2.5 * n_len
    # tangent point on line: centre + 2.5 * unit normal toward line (upward normal (-s_us, 1)/n_len)
    p_line = (ycen - 2.5 * s_us / n_len, zcen + 2.5 / n_len)
    p_vert = (yv, zcen)
    a0 = math.atan2(p_line[1] - zcen, p_line[0] - ycen)
    a1 = 0.0
    cands = []
    for s0, s1 in ((a0, a1), (a1, a0)):
        e1 = s1 if s1 >= s0 else s1 + 2.0 * math.pi
        cands.append([(ycen + 2.5 * math.cos(a), zcen + 2.5 * math.sin(a)) for a in np.linspace(s0, e1, 24)])
    # concave fillet stays in the notch: the arc whose midpoint is highest
    fil = max(cands, key=lambda arc: arc[len(arc)//2][1])
    if fil[0] != (ycen + 2.5 * math.cos(a0), zcen + 2.5 * math.sin(a0)) and abs(fil[0][0] - p_line[0]) > 1e-6:
        fil = list(reversed(fil))
    # print('fillet centre', round(ycen,3), round(zcen,3), 'p_line', tuple(round(v,3) for v in p_line), 'fil z range', round(min(p[1] for p in fil),3), round(max(p[1] for p in fil),3))
    fil = [tuple(map(float, p)) for p in fil]
    prof = [(yc, 188.0)] + bez + circ[1:]
    # underside from (175, 168) to tangent point on the slope
    prof += [p_line] + fil[1:] + [(yc, float(zcen))]   # Rev 3.6j: leave the fillet tangent point along the root, no upward hook
    cheek = prism_yz(prof, XC - 12.0, XC - 2.4)

    m = dcol + shelf + boss + cheek

    # Left rear taper of r3_08d moves inward from X 138.0 to X 136.0; trim the shelf to that line.
    y_end = 207.6
    x_end = 138.0 + (136.0 - 138.0) * (y_end - yc) / (284.0 - yc)
    left_poly = [(120.0, yc), (138.0, yc), (x_end, y_end), (120.0, y_end)]
    m -= Manifold.extrude(CrossSection([_ccw(left_poly)]), 110.0).translate([0, 0, 85.0])

    # cuts: supply-wire slot, F3 axle bore, 4 top bolt holes, supply wire fan
    m -= box(XC - 2.0, XC + 2.0, YW - 3.0, YW + 39.0, Z_RUN - 2.0, Z_RUN + 2.0)
    m -= cyl_x(M3, XC - 13, XC - 2.0, F3_Y, F3_Z)
    for y in NH_Y_36:
        for xx in (XC - 7.0, XC + 7.0):
            m -= tear_z(M3, ARM_Z0 - 9, ARM_Z0 + 1, xx, y)
    m -= wire_fan(True)
    # : front nozzle-holder bolts (Y 194) sit 1.5 mm behind the column rear face (Y 192.5); an M3 socket head (dia 5.5)
    # needs 2.75 mm. Set the column rear face back to Y 190.4 below the shelf (Z < 180), full width, so the head and a
    # straight 2.5 mm hex key have clearance. Shelf (Z 180..188), bolt holes and the printed r3_08d upper arm are unchanged.
    m -= box(XC - 13.0, XC + 13.0, NH_HEAD_RELIEF_Y_125, yc + 0.01, 90.0, ARM_Z0 - 8.0)   # only below the shelf underside Z 180
    #  (Rev 3.8w): solid lower cheek and Y adjustment slot for F4.
    m += cheek_f4_ld137()
    m -= f4_slot_ld137()
    m -= cyl_x(M3, XC - 13.0, XC - 2.0, F3_Y, F3_Z)   # restore the existing F3 axle bore
    return m

#  (Rev 3.8u): F4 second upper pulley, same 623 V-groove pulley, M3x16 cantilever axle and M3 nut as F3.
F4_Y_LD137 = 170.40           # nominal position, 8.0 deg nozzle entry
F4_Z_LD137 = 145.0
F4_SLOT_Y0_LD137 = 166.15     # axle centre range: front end = Rev 3.8u position
F4_SLOT_Y1_LD137 = 174.00     # rear end limited by wire clearance to the column
F4_CHEEK_FRONT_LD137 = 161.40 # 3.05 mm in front of the slot at its front end
F4_CHEEK_BOT_LD137 = 138.0
F4_CHEEK_BACK_LD137 = 190.0
F4_CHEEK_BOT_R_LD137 = 4.0
F4_CHEEK_ROOT_R_LD137 = 2.0

def f4_slot_ld137():
    y0, y1, z = F4_SLOT_Y0_LD137, F4_SLOT_Y1_LD137, F4_Z_LD137
    h = M3 / 2.0
    a, b = XC - 13.0, XC - 2.0
    return Manifold.batch_hull([cyl_x(M3, a, b, y0, z), cyl_x(M3, a, b, y1, z)])

def cheek_f4_ld137():
    """Rev 3.8w solid slab. The drawn Y 168 front edge cannot contain the adjustment slot with 3 mm walls,
    so the front edge is at Y 161.40. A tangent S blend joins it to the front of the F3 ear at (Y 168, Z 175)."""
    yf, zb, yk = F4_CHEEK_FRONT_LD137, F4_CHEEK_BOT_LD137, F4_CHEEK_BACK_LD137
    rb = F4_CHEEK_BOT_R_LD137
    y3, z3 = F3_Y - 7.0, F3_Z
    p0 = np.array([y3, z3]); p1 = np.array([y3, z3 - 6.0])
    p2 = np.array([yf, z3 - 7.0]); p3 = np.array([yf, z3 - 13.0])
    blend = [tuple((1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t**2*p2 + t**3*p3) for t in np.linspace(0.0, 1.0, 65)]
    # bottom front corner: from the front edge down and back to the horizontal bottom
    corner = [(yf + rb + rb*math.cos(a), zb + rb + rb*math.sin(a)) for a in np.linspace(math.pi, 1.5*math.pi, 49)]
    prof = [(yk, z3)] + [tuple(map(float, q)) for q in blend] + corner + [(yk, zb)]
    slab = prism_yz(prof, XC - 12.0, XC - 2.4)

    # Concave fillet beneath the cheek where its horizontal bottom meets the curved column front.
    # Each X section follows the local front of the D column.
    rr = F4_CHEEK_ROOT_R_LD137
    xs = list(np.linspace(XC - 12.0, XC - 2.4, 49))
    rings = []
    for x in xs:
        dx = x - XC
        yc = 192.5 - math.sqrt(max(0.0, 144.0 - dx*dx))
        yc = min(yc, yk - 0.2)
        # fillet diameter shrinks near the outer left edge where little column remains
        rloc = min(rr, max(0.2, yk - yc))
        arc = [(yc + rloc*math.cos(a) - rloc, zb - rloc + rloc*math.sin(a)) for a in np.linspace(0.5*math.pi, 0.0, 25)]
        ring = [(yk, zb + 0.5), (yc + 0.2, zb + 0.5), (yc - rloc, zb + 0.5), (yc - rloc, zb)] + arc[1:] + [(yc, zb-rloc), (yk, zb-rloc)]
        rings.append(ring)
    n = len(rings[0])
    V = [[x, float(y), float(z)] for x, ring in zip(xs, rings) for y, z in ring]
    F = []
    # triangulate end caps with shapely constrained triangulation below
    from shapely.geometry import Polygon
    import shapely
    lookup = []
    for k in (0, len(xs)-1):
        poly = Polygon(rings[k])
        tris = shapely.constrained_delaunay_triangles(poly)
        mp = { (round(float(y),8), round(float(z),8)): i for i,(y,z) in enumerate(rings[k]) }
        for tr in tris.geoms:
            ids = [mp[(round(float(y),8),round(float(z),8))] + k*n for y,z in list(tr.exterior.coords)[:3]]
            F.append(ids if k else ids[::-1])
    for k in range(len(xs)-1):
        for j in range(n):
            j2=(j+1)%n
            a0=k*n+j; a1=k*n+j2; b0=(k+1)*n+j; b1=(k+1)*n+j2
            F.extend([[a0,a1,b1],[a0,b1,b0]])
    tm = trimesh.Trimesh(vertices=np.array(V), faces=np.array(F), process=True)
    tm.fix_normals()
    if tm.volume < 0:
        tm.invert()
    root = from_tm(tm)
    # keep the root fillet in front of the existing column and below the cheek bottom
    root -= box(XC-13, XC-2.3, 150, 191, zb, zb+2)
    return slab + root

def build_08f():
    """Carriage spool cradle (Rev 3.6): locates on r3_08 saddle via 2 x 4.99x16 steel dowels (5.60 mm slots open toward -Y with 0.8 mm lead-in chamfers, ; old M3x14 screws removed)
    and clamps to r3_08 hanger via 2 x M3x20 horizontal tie bolts into top-drop 5.80 mm M3 captive-nut slots in the front tabs. Prints flat, no supports."""
    import shapely.geometry as sg
    yc, zc = SPOOL_YC, SPOOL_ZC
    foot = sg.Polygon([(H_Y1, PL_Z1), (352.0, PL_Z1), (352.0, PL_Z1 + 6.0), (H_Y1, PL_Z1 + 6.0)])
    web = sg.Point(yc, zc).buffer(13.5, 48).union(foot).convex_hull
    web_pts = list(web.exterior.coords)[:-1]
    #  (the designer, Dec 27): his supply spool is 45 mm wide. Inner gap widened 36 -> 51 mm (2 mm felt + 45 mm spool + 2 mm plain washer, 1 mm running clearance each side).
    # Arms stay 6.0 thick and centred on XC: inner faces X 124.5 / 175.5, outer faces X 118.5 / 181.5. Dowels, dowel slots and rear M3x12 unchanged.
    xl0, xr1 = XC - CRADLE_HALF_W_130C, XC + CRADLE_HALF_W_130C
    m = prism_yz(web_pts, xl0, xl0 + 6.0) + prism_yz(web_pts, xr1 - 6.0, xr1)
    # Front tabs widened inboard to XC +- 2.5 (X 126..147.5 and 152.5..174) for >= 1.6 mm wall around 5.80 mm captive-nut slots at XC +- 7.0
    m += box(xl0, XC - 2.5, H_Y1, H_Y1 + 13.0, PL_Z1, PL_Z1 + 6.0) + box(XC + 2.5, xr1, H_Y1, H_Y1 + 13.0, PL_Z1, PL_Z1 + 6.0)
    # Raised captive-nut boss at rear half of front tabs (Y 306.5..313.0, Z 167..174.5) so top-drop 5.80 mm nut sits cleanly above saddle
    m += box(XC - 11.5, XC - 2.5, 306.5, H_Y1 + 13.0, PL_Z1, PL_Z1 + 7.5) + box(XC + 2.5, XC + 11.5, 306.5, H_Y1 + 13.0, PL_Z1, PL_Z1 + 7.5)
    m += box(xl0, xr1, 346.0, 352.0, PL_Z1, PL_Z1 + CRADLE_RB_BAR_H_116)                                                     # rear tie bar (Rev 3.8: 6.0 tall, was 8.0)
    m -= tear_x(M8, xl0 - 1, xr1 + 1, yc, zc, 0.0, 1.0)
    m -= prism_yz([(323.0, PL_Z1 - 1.0), (337.0, PL_Z1 - 1.0), (337.0, 177.0), (330.0, 184.0), (323.0, 177.0)], xl0 - 1, xr1 + 1)   # pointed-arch tunnel for the X lead screw (Y 326..334, Z 169..177), 45 deg roof
    # Rev 3.6: 4.99 x 16 mm steel dowels at (XC +-13, DOWEL_Y 303.5); 5.18 mm snug slip fit through 11.0 mm boss+tab (+ 5.0 blind in r3_08 = 16.0 mm)
    for xx in (XC - 13.0, XC + 13.0):
        m += cyl_z(9.5, PL_Z1 + 5.9, PL_Z1 + 11.0, xx, DOWEL_Y) ^ box(xx - 6.0, xx + 6.0, H_Y1, DOWEL_Y + 3.1, PL_Z1 + 5.9, PL_Z1 + 11.0)
        #  (the designer, Dec 27): slots widened to 5.60 mm (dowels only constrain) with 0.8 mm x 45 deg lead-in chamfers at the front mouths.
        w2 = DOWEL_SLOT_W_08F / 2
        ch = DOWEL_SLOT_CHAMFER_08F
        m -= cyl_z(DOWEL_SLOT_W_08F, PL_Z1 - 0.1, PL_Z1 + 11.1, xx, DOWEL_Y)
        #  (the designer, Dec 27): dowel bores opened into slots toward -Y (front, toward the vertical hanger plate Y 292..300).
        # The front wall was only 0.85 mm (bore front Y 300.85, tab front Y 300); the cradle now slides onto the dowels from the rear (+Y).
        m -= box(xx - w2, xx + w2, H_Y1 - 1.0, DOWEL_Y, PL_Z1 - 0.1, PL_Z1 + 11.1)
        lead = [(xx - w2 - ch, H_Y1 - 1.0), (xx + w2 + ch, H_Y1 - 1.0), (xx + w2 + ch, H_Y1), (xx + w2, H_Y1 + ch),
                (xx - w2, H_Y1 + ch), (xx - w2 - ch, H_Y1)]
        m -= Manifold.extrude(CrossSection([_ccw(lead)]), 11.2).translate([0, 0, PL_Z1 - 0.1])
    # Rev 3.6: 2 x top-drop 5.80 mm M3 captive-nut slots (Y 307.2..310.0, open +Z) + 3.3 mm clearance bores for 2 x M3x20 from hanger front (Y 292 -> reaches Y 312.0)
    # Rev 3.8: front tie-bolt bores and captive-nut pockets removed (the designer markup)
    m -= cyl_z(M3, PL_Z1 - 0.1, PL_Z1 + CRADLE_RB_BAR_H_116 + 0.1, XC, CRADLE_RB_Y_116)   # Rev 3.8: rear-center vertical dia 3.4 clearance hole for M3x12
    m -= prism_yz([(315.0, PL_Z1 - 1.0), (345.0, PL_Z1 - 1.0), (345.0, 186.5), (330.0, 201.5), (315.0, 186.5)], XC + 17.5, xr1 + 1.0)   # pointed-arch portal over r3_08e
    return m

# ================= 09 lower under-pass arm, 09b pulley, 09d flange =================
# Rev 3.8d (): the glued sleeve V puts the 0.25 mm wire centre at R 12.15 + 0.125*sqrt(2) = 12.327 from the bearing axis.
# Front bearing axis moved rearward so that wire centre sits on the upper nozzle line YW = 170.0 (cutting wire vertical).
Y_BRG_SLV = YW + 12.15 + 0.125 * math.sqrt(2.0)   # 182.327 (was Y_BRG_F = 181.0)
P09_SLOT_REAR_WALL = 2.0   # Rev 3.8d: both captive-nut slots moved 1.0 mm rearward (rear wall 3.0 -> 2.0) so the M4 scallop wall is 1.5 mm
P09_CORNER_R_LD137 = 13.4   # : rear-pulley channel corner fillet radius (Rev 3.8w; was R 2.0, limited by the R 11 pulley flanges)
def build_09():
    """Lower under-pass arm (Rev 3.6: 2 x 5.80 mm M3 captive-nut slots in hanger flange for 2 x M3x16 entering from r3_08 rear Y=300;
    floating hard-90 printing shelves on bottom rail, right stem rib, and fairlead replaced with 45 deg support-free transitions; prints xface)."""
    xl = lambda a: XC + a
    plate = prism_yz([(Y_BRG_F, J_Z0), (STEM_Y0, J_Z0), (STEM_Y0, 27.5), (Y_BRG_F, 27.5)], xl(-10.0), xl(-5.3))
    plate += cyl_x(20.0, xl(-10.0), xl(-5.3), Y_BRG_F, Z_BRG_F)
    rib = box(xl(-10), xl(10), Y_BRG_F, STEM_Y0, 1.5, 4.0)
    # Rev 3.6: 45 deg chamfered stiffening rail (replaces floating hard-90 box at X 157.5..160, Z 4..8); clears p09d_B (X 155.3) by 1.7 mm, zero overhang in xface (+X print-up)
    rail = prism_xz([(xl(7.0), 4.0), (xl(10.0), 4.0), (xl(10.0), 7.0)], Y_BRG_F, STEM_Y0)
    stem = box(xl(-10), xl(10), STEM_Y0, STEM_Y1, J_Z0, ARCH_Z1)
    # Left edge rib sits on print bed (X 140..145); right edge rib (X 155..160) gets a 45 deg ramp from X 151..155 (2.8 mm clear of return wire at X 150, Y 281.2)
    rib_L = box(xl(-10), xl(-5.0), STEM_Y0 - 4, STEM_Y0, 20, ARCH_Z1)
    rib_R = Manifold.extrude(CrossSection([_ccw([
        (xl(1.0), STEM_Y0), (xl(5.0), STEM_Y0 - 4.0), (xl(10.0), STEM_Y0 - 4.0), (xl(10.0), STEM_Y0)
    ])]), ARCH_Z1 - 28.0).translate([0, 0, 28.0])
    arch = box(xl(-10), xl(10), STEM_Y0, H_Y0, ARCH_Z0, ARCH_Z1)
    flange = box(xl(-10), xl(10), H_Y0 - 8.0, H_Y0, ARCH_Z0, 156.0)
    # Fairlead with 45 deg -X transition so it starts cleanly off rib_L with zero overhang in xface
    fair = Manifold.extrude(CrossSection([_ccw([
        (xl(-7.2), STEM_Y0 - 4.0), (xl(-6.0), STEM_Y0 - 5.2), (xl(6.0), STEM_Y0 - 5.2), (xl(6.0), STEM_Y0), (xl(-7.2), STEM_Y0)
    ])]), ARCH_Z1 - ARCH_Z0).translate([0, 0, ARCH_Z0])
    m = plate + rib + rail + stem + rib_L + rib_R + arch + flange + fair
    CH = 2.4                                                              # 45 deg fillet-chamfer where arch underside meets stem rear face
    m += prism_yz([(STEM_Y1 - 0.01, ARCH_Z0 + 0.01), (STEM_Y1 + CH, ARCH_Z0 + 0.01), (STEM_Y1 - 0.01, ARCH_Z0 - CH)], xl(-10), xl(10))
    m -= cyl_z(3.0, ARCH_Z0 - 1, ARCH_Z1 + 1, XC, Y_RET)
    m -= box(xl(-1.0), xl(1.0), STEM_Y0 - 6, Y_RET, ARCH_Z0 - 1, ARCH_Z1 + 1)
    m -= cone_z(3.5, 1.5, ARCH_Z1 - 2.0, ARCH_Z1 + 0.001, XC, Y_RET)
    m -= cone_z(1.5, 3.5, ARCH_Z0 - 0.001, ARCH_Z0 + 2.0, XC, Y_RET)
    m -= cyl_x(M8, xl(-11), xl(-5), Y_BRG_SLV, Z_BRG_F)   # Rev 3.8d: front M8 bore moved rearward to Y 182.327
    m -= cyl_x(M8, xl(-11), xl(-5), Y_PUL_R, Z_PUL_R)
    # Rev 3.6: 2 x 5.80 mm M3 captive-nut slots opening on +X (print-up in xface -> zero overhang) + 3.3 mm teardrop bores
    # Rear wall Y 289.0..292.0 (3.0 mm), nut slot Y 286.2..289.0 (2.80 mm), front wall Y 284.0..286.2 (2.2 mm); M3x16 from r3_08 rear (Y 300) ends flush at Y 284.0
    for z in P09_BOLT_Z:
        m -= tear_y(CN_BORE, H_Y0 - 8.5, H_Y0 + 0.5, XC, z, 1.0, 0.0)
        m -= box(XC - 3.2, xl(10.2), H_Y0 - P09_SLOT_REAR_WALL - CN_H, H_Y0 - P09_SLOT_REAR_WALL, z - CN_AF / 2, z + CN_AF / 2)   # Rev 3.8d: slot Y 287.2..290.0
    # Rev 3.6d: straight +X access for the bottom-rear M4 gearbox bolt of r3_10 (axis Y 281.2, Z 139.0) was blocked by this flange front face (Y 284.0).
    # Clearance scallop dia 9.0 along X through the flange (X 140..160): reaches Y 285.7, leaving 0.5 mm to the captive-nut slot (Y 286.2);
    # Z 134.5..143.5, 0.85 mm below the Z 146 slot band. Hole axis along X = vertical in the xface print, support-free.
    m -= cyl_x(9.0, xl(-10.0) - 1.0, xl(10.0) + 1.0, TK_Y + 14.0, TK_Z - 11.0)
    #  (Rev 3.8w): concave R 13.4 fillet in the rear-pulley channel corner where the channel floor (Z 4.0) meets the stem
    # front face (Y 283.0), across the full channel X 144.7..160.0. Runs from Y 269.6 on the floor to Z 17.4 on the rear wall.
    # The earlier Rev 3.8u R 2.0 limit was a calculation error. Guides the pushed wire up around the rear pulley and fills the corner.
    Rf = P09_CORNER_R_LD137
    cy_, cz_ = STEM_Y0 - Rf, 4.0 + Rf
    arc = [(cy_ + Rf * math.cos(a), cz_ + Rf * math.sin(a)) for a in np.linspace(1.5 * math.pi, 2.0 * math.pi, 129)]
    prof = [(STEM_Y0, 4.0)] + arc
    m += prism_yz(prof, xl(-5.3), xl(10.0))
    #  (Rev 3.8v): taper the square underside ledge of the right stem rib (Z 28.0, X 151..160, from the rib front back to
    # the rear wall Y 283.0). 45 deg from vertical: from (Y 283.0, Z 28.0) on the rear wall up and forward to (Y 279.0, Z 32.0),
    # cut across X 150.9..160.1 so a wire pushed up the rear wall is guided forward and up instead of catching on the ledge.
    tc = [(STEM_Y0 + 0.01, 28.0), (STEM_Y0 - 4.0, 32.0), (STEM_Y0 - 6.0, 32.0), (STEM_Y0 - 6.0, 25.0), (STEM_Y0 + 0.01, 25.0)]
    m -= prism_yz(tc, xl(0.9), xl(10.1))
    return m

def build_09b():
    zc = PUL_W / 2
    pts = [(4.2, 0), (11, 0), (11, zc - PUL_GROOVE), (10.0, zc), (11, zc + PUL_GROOVE), (11, PUL_W), (4.2, PUL_W)]
    return Manifold.revolve(CrossSection([pts]), SEG)

# ---- Rev 3.8a (): separate inner-race spacers; Rev 3.8c: one glued outer-race guide sleeve replaces the two retainer rings ----
# Ceramic 608-2RS assumed 8 x 22 x 7 (r3_lib BRG_D 22.0, BRG_W 7.0); inner race OD approx 12.0 (spacers_06.py IR_OD).
RET_RECESS = 0.30        # sleeve ends sit 0.30 mm inboard of the bearing side faces (glue squeeze-out stays off the side seals)
SLV_LEN = 6.40           # 7.00 - 2 x 0.30
SLV_BORE_R = 11.15       # bore dia 22.30, 0.15 mm radial glue gap to the 22.0 outer race
SLV_LEAD_R = 11.55       # 45 deg lead-in mouth dia 23.10 at both ends
SLV_OD_R = 13.00         # OD 26.0, same as the old rings: 0.5 mm to the bottom rib top (Z 4.0)
SLV_ROOT_R = 12.15       # V root dia 24.30; 1.00 mm radial wall over the bore
SLV_CH = 0.40            # lead-in chamfer length
SP_ID, SP_OD, SP_CH = 8.40, 11.50, 0.25
P09_PLATE_FACE = XC - 5.3   # r3_09 bearing plate +X face, X 144.7
SP_L_NOM, SP_R_NOM = 1.8, 1.8
SPACER_SET = (1.0, 1.4, 1.8, 2.2, 2.6, 3.0, 3.4, 3.8, 4.2, 4.6, 5.0, 5.4)
def spacer_name(h):
    return "r3_09e_inner_race_spacer_%s_x2.stl" % ("%.1f" % h).replace(".", "p")
def build_09d():
    """Rev 3.8c ceramic 608-2RS outer-race guide sleeve (x1).
    One printed sleeve slides over the 22.0 mm outer race and is glued to it, spinning with it.
    Bore dia 22.30 (0.15 mm radial glue gap), 45 deg lead-in chamfers to dia 23.10 at both ends for easy insertion.
    Length 6.40, ends 0.30 inboard of the bearing side faces. OD 26.0.
    Continuous 90 deg (45 deg flanks) V-groove centered on the bearing mid-plane, root dia 24.30,
    1.00 mm radial wall over the bore. The V centers the 0.25 mm wire; no slot, no lips.
    Glue stays in the bore, away from the outside wire path. No contact with the inner race, spacers, arm or nut.
    Prints flat, one end face on the bed (all slopes 45 deg)."""
    L = SLV_LEN; zm = L / 2; hw = SLV_OD_R - SLV_ROOT_R
    pts = [
        (SLV_LEAD_R, 0.00),
        (SLV_OD_R, 0.00),
        (SLV_OD_R, zm - hw),
        (SLV_ROOT_R, zm),
        (SLV_OD_R, zm + hw),
        (SLV_OD_R, L),
        (SLV_LEAD_R, L),
        (SLV_BORE_R, L - SLV_CH),
        (SLV_BORE_R, SLV_CH),
    ]
    return Manifold.revolve(CrossSection([_ccw(pts)]), SEG)
def build_09e(h):
    """Rev 3.8a inner-race spacer (printed), ID 8.40, OD 11.50 (inside the approx 12.0 inner race OD), height h.
    Carries the M8 clamp load between the r3_09 plate / M8 nut and the stationary inner race. 0.25 mm OD edge breaks."""
    ri, ro, ch = SP_ID / 2, SP_OD / 2, min(SP_CH, h / 3.0)
    pts = [(ri, 0), (ro - ch, 0), (ro, ch), (ro, h - ch), (ro - ch, h), (ri, h)]
    return Manifold.revolve(CrossSection([_ccw(pts)]), SEG)

# ================= 10 worm gearmotor take-up bracket =================
# ---- Rev 3.6: clean redesign from scratch for the upright 5840-31ZY ----
TKM_XF = 134.0                      # mounting-boss contact plane (print bed in xface)
TKM_XP1 = 139.6                     # plate +X face (5.6 mm plate)
TK_MOUNT_X = (146.0, 154.5)         # Rev 3.6 pair (retired in Rev 3.6d)
TK_MOUNT_Z = 178.0
TK_FOOT_Y0 = 284.0
TK_FOOT_X1 = 159.5
TK_FOOT_Z0, TK_FOOT_Z1 = 173.8, 182.2
# ---- Rev 3.6d: wide vertical M3 spread on a right-hand flange, clear of all 4 M4 gearbox bolts ----
TK_MOUNT_X_36D = 167.0              # bolt column on the right flange (X 162..172)
TK_MOUNT_Z_36D = (144.0, 182.0)     # bottom / top M3x12, 38.0 mm vertical spread
TK_SLOT_Y0_36D = 294.6              # captive-nut slot Y 294.6..297.4 in r3_08 (2.6 mm front wall, 2.6 mm rear wall)
TK_FL_Y0 = 287.0                    # flange front face: 5.8 mm behind the top-rear M4 axis (Y 281.2) -> M4 access corridor clear
TK_FL_X0, TK_FL_X1 = 162.0, 172.0   # right flange (p09 ends at X 160)
TK_FL_Z0, TK_FL_Z1 = 138.0, 183.5   # below the supply-wire fan (Z >= 183.9)
TK_WEB_Z0 = 158.0                   # connecting web bottom, 2.0 above r3_09 top (Z 156)
TK_M4_BORE_38R = 4.8                # Rev 3.8r (): 4 x M4 gearbox clearance holes, was 4.3
TK_M3_BORE_38R = 3.6                # Rev 3.8r (): 3 x M3 carriage mounting holes, was 3.3
TK_BORE_38S = 20.0                 # Rev 3.8s (): shaft bore, was 18.0; lets the 18 mm r3_10d spool pass through the bracket
def build_10d():
    """r3_10d: printable direct-drive take-up spool, 12 mm barrel, 18 mm flanges (, was 28 / 32), D-bore 8.25 / flat 7.25. Prints with the -X flange on the bed."""
    import takeup34 as TK
    return TK.build_takeup_spool()

def build_10():
    """Rev 3.6g take-up bracket for upright 5840-31ZY worm gearmotor:
    - Lowered 14.0 mm (TK_Z 150 -> 136) so the gearbox top (Z 174) clears a 3rd M3x12 bolt on the upper-left corner of r3_08 (X 133, Z 182).
    - 3 x M3x12 mounting bolts at (133, 182), (167, 182), (167, 144) into side-entry 5.80 mm captive-nut slots in r3_08 (Y 294.6..297.4).
    - All 4 M4 gearbox bolts (Y 253.2/281.2, Z 125.0/165.0) clear cleanly from +X; cradle tie-bolt notches have 45 deg roofs.
    - Prints yrear (Y 292 rear mounting flange flat on bed, -Y print-up), support-free.
    Rev 3.8r (, ABS): M4 holes dia 4.8, M3 holes dia 3.6, rear-web tie-bolt notches filled.
    Rev 3.8s (): shaft bore opened from dia 18.0 to dia 20.0 so the 18 mm r3_10d take-up spool slides straight through the bracket without removing the spool from the motor shaft. Teardrop still points -Y (print up in yrear)."""
    import shapely.geometry as sg
    r_c = 6.0
    dz_tk = TK_Z - 150.0                                              # -14.0 mm drop
    z_p0, z_p1 = 131.5 + dz_tk, 186.5 + dz_tk                        # 117.5 .. 172.5
    plate_2d = sg.box(246.0 + r_c, z_p0 + r_c, 292.0 - r_c, z_p1 - r_c).buffer(r_c, resolution=16)
    rear_strip = sg.box(282.0, z_p0 + 6.0, 292.0, z_p1)
    plate_2d = plate_2d.union(rear_strip)
    m = prism_yz(list(plate_2d.exterior.coords)[:-1], TKM_XF, TKM_XP1)
    # Rear flange slab (Y 287..292, 5.0 mm thick, sits flat on Y=292 bed in yrear)
    m += box(128.0, TKM_XP1, TK_FL_Y0, 292.0, 175.0, 187.0)          # left-top ear for 3rd M3 at (133, 182), above gearbox Z<=174
    m += box(TKM_XF, TKM_XP1, TK_FL_Y0, 292.0, 165.0, 175.1)         # neck joining left ear to motor plate
    m += box(TKM_XF, TK_FL_X1, TK_FL_Y0, 292.0, TK_WEB_Z0, TK_FL_Z1) # rear web (Z 158..183.5, clears r3_09 Z<=156 and wire_fan Z>=185.1)
    m += box(TK_FL_X0, TK_FL_X1, TK_FL_Y0, 292.0, TK_FL_Z0, 187.0)   # right flange (Z 138..187)
    # Rev 3.8r (): the two 6.5 x 6.5 cradle tie-bolt notches (X 139.8..146.3 and 153.7..160.2, Z 167.6..174.1, with 45 deg roofs)
    # are filled; the Rev 3.7 cradle tie bolts were removed in Rev 3.8.
    # 3 x M3 mounting holes (vertical in yrear -> clean cyl_y). Rev 3.8r: dia 3.6 (was CN_BORE 3.3) for ABS shrinkage.
    for xx, zz in TK_BOLTS_36G:
        m -= cyl_y(TK_M3_BORE_38R, TK_FL_Y0 - 1, 293.0, xx, zz)
    # Shaft bore + 4 x M4 holes + counterbores (horizontal in yrear -> teardrop pointing -Y)
    m -= tear_x(TK_BORE_38S, TKM_XF - 1, TKM_XP1 + 1, TK_Y, TK_Z, ay=-1.0, az=0.0)   # Rev 3.8s: dia 20.0 (was 18.0) so the 18 mm r3_10d spool flanges slide through
    for dy in (-14.0, 14.0):
        for dz in (-11.0, 29.0):
            m -= tear_x(TK_M4_BORE_38R, TKM_XF - 1, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz, ay=-1.0, az=0.0)   # Rev 3.8r: dia 4.8 (was 4.3) for ABS shrinkage
            m -= tear_x(8.4, TKM_XP1 - 2.5, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz, ay=-1.0, az=0.0)
    m -= wire_fan(True, mx=3.0, mz=3.0)
    # Rev 3.8m (): Rev 3.7 forward/down axle arm + printed journal removed; direct-drive take-up spool back on the +X motor shaft (Rev 3.6g r3_10).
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

# ================= 18 outside corner bracket, rear-left base corner (, approved Dec 27 2026) =================
# Frame coords: X right, Y rear, Z up, mm. Base bars Z 0..20, bar_L X 0..20, bar_Rr Y 320..340.
# Plain full L: left leg on the bar_L outside face (X -6..0, Y 250..346), rear leg a straight uniform 6 mm wall
# on the bar_Rr rear face (Y 340..346, X 0..52). Height 19.5 (0.5 below the bar tops). Left bolts Y 272, 302.
# Rear bolts X 32, 48. 1.5 mm corner relief notch at the inside corner. 4 x M3x12 + sliding T-nuts.
# Geometry is the approved v3 draft (project files), unchanged.
def build_18():
    T = 6.0; H = 19.5; HOLE_D = 3.4; ZC = 10.0; r = 1.5
    m = box(-T, 0.0, 250.0, 340.0 + T, 0.0, H) + box(0.0, 52.0, 340.0, 340.0 + T, 0.0, H)
    tri = CrossSection([(-r, 340.0 - r), (0.0, 340.0 - r), (0.0, 340.0), (r, 340.0), (r, 340.0 + r), (-r, 340.0 + r)])
    m = m - Manifold.extrude(tri, H + 2.0).translate([0, 0, -1.0])
    for y in (272.0, 302.0):
        m = m - cyl_x(HOLE_D, -T - 1.0, 1.0, y, ZC, 64)
    for x in (32.0, 48.0):
        m = m - cyl_y(HOLE_D, 339.0, 340.0 + T + 1.0, x, ZC, 64)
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
    ("r3_09d_ceramic_guide_sleeve_x1.stl",          build_09d, "flat", 1),
    ("r3_09e_inner_race_spacer_1p0_x2.stl",        (lambda h=1.0: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_1p4_x2.stl",        (lambda h=1.4: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_1p8_x2.stl",        (lambda h=1.8: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_2p2_x2.stl",        (lambda h=2.2: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_2p6_x2.stl",        (lambda h=2.6: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_3p0_x2.stl",        (lambda h=3.0: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_3p4_x2.stl",        (lambda h=3.4: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_3p8_x2.stl",        (lambda h=3.8: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_4p2_x2.stl",        (lambda h=4.2: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_4p6_x2.stl",        (lambda h=4.6: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_5p0_x2.stl",        (lambda h=5.0: build_09e(h)), "flat", 2),
    ("r3_09e_inner_race_spacer_5p4_x2.stl",        (lambda h=5.4: build_09e(h)), "flat", 2),
    ("r3_10_worm_takeup_bracket_x1.stl",             build_10, "yrear", 1),
    ("r3_10d_direct_drive_takeup_spool_x1.stl",     build_10d, "xface", 1),
    ("r3_11_power_box_base_x1.stl",                 R33.build_11, "yfront", 1),
    ("r3_12_power_box_lid_x1.stl",                  R33.build_12, "yrear", 1),
    ("r3_13_logic_box_base_x1.stl",                 R33.build_13, "yfront", 1),
    ("r3_14_logic_box_lid_x1.stl",                  R33.build_14, "yrear", 1),
    ("r3_15a_uno_enclosure_base_x1.stl",            R33.build_15a, "flat", 1),
    ("r3_15b_uno_enclosure_lid_x1.stl",             R33.build_15b, "upside", 1),
    ("r3_16_resistor_clip_x1.stl",                  build_16, "upside", 1),
    ("r3_18_outside_corner_bracket_x1.stl",         build_18, "flat", 1),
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
