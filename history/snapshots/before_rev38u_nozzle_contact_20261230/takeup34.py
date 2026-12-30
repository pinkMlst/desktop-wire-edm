"""Rev 3.5 take-up drive: the designer's 5840-31ZY dual-shaft worm gearmotor + spool, shaft axis along X, motor cylinder rotated 90 deg to point straight UP (+Z).
Gearbox 58 (along Z) x 39.5 (Y) x 26.7 (X); motor cylinder 31 OD x 57 above the gearbox. Dual 8 mm D shafts, 15 mm beyond the 4.5 mm
bearing bosses (66.7 tip to tip): +X shaft carries the take-up spool, -X shaft is the manual wind knob.
Rotation is -90 deg about X from the Rev 3.4 pose (motor pointed -Y)."""
from r3_lib import *

TKM_XF = 134.0        # mounting-boss plane on the spool side
GB_T = 26.7
BOSS_M, BOSS_B = 2.0, 4.5

def _up(m):
    return m.translate([0, -TK_Y, -TK_Z]).rotate([-90, 0, 0]).translate([0, TK_Y, TK_Z])

def motor_parts():
    ys, zs = TK_Y, TK_Z
    g1 = TKM_XF - BOSS_M; g0 = g1 - GB_T
    xc = (g0 + g1) / 2.0
    y_motor_end = ys - 38.0; y_far = ys + 20.0
    gb = box(g0, g1, y_motor_end, y_far, zs - 19.75, zs + 19.75)
    for u in (11.0, -29.0):
        for v in (-14.0, 14.0):
            gb += cyl_x(7.0, g1, g1 + BOSS_M, ys + u, zs + v) + cyl_x(7.0, g0 - BOSS_M, g0, ys + u, zs + v)
    gb += cyl_x(16.0, g1, g1 + BOSS_B, ys, zs) + cyl_x(16.0, g0 - BOSS_B, g0, ys, zs)
    mot = cyl_y(31.0, y_motor_end - 57.0, y_motor_end, xc, zs)
    rear = cyl_y(24.0, y_motor_end - 62.0, y_motor_end - 57.0, xc, zs)
    sh_p = cyl_x(8.0, g1 + BOSS_B, g1 + BOSS_B + 15.0, ys, zs)
    sh_m = cyl_x(8.0, g0 - BOSS_B - 15.0, g0 - BOSS_B, ys, zs)
    return dict(gear=_up(gb), motor=_up(mot + rear), shaft_p=sh_p, shaft_m=sh_m)

# Rev 3.8m corrected: printable direct-drive take-up spool r3_10d on the 8 mm D shaft.
# D-bore matches the previous pinion r3_10b: dia 8.25, flat at 7.25 from centre, flat on +Z.
SP_X0 = 140.6            # 1.0 mm off the r3_10 bracket face (X 139.6)
SP_FL_T = 1.6            # flange thickness
#  (the designer, Dec 27): make the spool as small as possible. Barrel 12.0 leaves a 1.875 mm wall around the 8.25 D-bore;
# flanges 18.0 give 3.0 mm radial winding depth. Spool radius is independent of TK_R (TK_Y / TK_Z still set the motor position).
SP_BARREL_D = 12.0       # was 2 * TK_R = 28.0
SP_FLANGE_D = 18.0       # was 32.0
SP_BORE_D = 8.25
SP_BORE_FLAT = 7.25

def build_takeup_spool(tip=151.5):
    x1 = min(152.5, tip - 0.1)          # 151.4, 0.1 short of the shaft tip
    yc, zc = TK_Y, TK_Z
    m = cyl_x(SP_BARREL_D, SP_X0, x1, yc, zc, 96)
    m += cyl_x(SP_FLANGE_D, SP_X0, SP_X0 + SP_FL_T, yc, zc, 96)
    m += cyl_x(SP_FLANGE_D, x1 - 0.9, x1, yc, zc, 96)   # +X flange 0.9 thick so its inner face (150.5) clears the return wire (ends X 150.32)
    bore = cyl_x(SP_BORE_D, SP_X0 - 1, x1 + 1, yc, zc, 64)
    zf = zc + (SP_BORE_FLAT - SP_BORE_D / 2.0)
    bore -= box(SP_X0 - 1.1, x1 + 1.1, yc - SP_BORE_D, yc + SP_BORE_D, zf, zc + SP_BORE_D)
    return m - bore

def items():
    P = motor_parts()
    tip = P["shaft_p"].bounding_box()[3]
    spool = build_takeup_spool(tip)
    return {
        "motor_take": (P["gear"] + P["motor"], "motor", "motor", "5840-31ZY dual-shaft worm gearmotor, upright (gearbox 58 x 39.5 x 26.7, motor 31 x 57 pointing up)"),
        "shaft_take": (P["shaft_p"] + P["shaft_m"], "hw", "hw", "5840-31ZY dual 8 mm D output shafts (66.7 tip to tip): +X spool, -X manual knob"),
        "spool_take": (spool, "hw", "#4dabf7", "r3_10d printable direct-drive take-up spool on the +X 8 mm D shaft, 12 mm barrel, 18 mm flanges, D-bore 8.25 / flat 7.25"),
    }
