D="project files"
p=D+"build_rev3.py"; s=open(p).read()
a=s.index("TK_BOLT_PTS = ")
b=s.index("def build_15():")
new='''TK_BOLT_PTS = ((XC - 21.0, H_Y0 - 4.0), (XC - 16.0, H_Y0 - 4.0))
# ---- Rev 3.4: r3_10 for the 5840-31ZY dual-shaft worm gearmotor ----
# Motor: shaft axis along X, gearbox mounting-boss plane (facing the spool, +X) at X = TKM_XF.
TKM_XF = 134.0                      # mounting-boss contact plane
TKM_XP1 = 139.6                     # plate +X face (5.6 mm plate); p09 / spool side starts X 140
TKM_U_HOLES = (11.0, -29.0)          # hole columns relative to shaft: +11 toward far end, -29 toward motor end
def build_10():
    """Rev 3.4 take-up bracket for the 5840-31ZY (gearbox 58 x 39.5 x 26.7, 4 x M4 clearance on 40 x 28, shaft 20 from the far end).
    Vertical side plate X 134.0..139.6 (motor mounting face on -X), Y 231.5..292, Z 126..188, plus a 6 mm top flange under r3_08d
    (X 110..139.6, Y 284..292) held by the two existing M3 screws from the top of the arm. 4 x M4 clearance holes with hex nut pockets
    (AF 7.4, 3.4 deep) on the +X face; dia 18 shaft / bearing-boss clearance. Prints with the +X face on the bed (xface_r)."""
    m = box(TKM_XF, TKM_XP1, 231.5, 292.0, 126.0, ARM_Z0)
    m += box(110.0, TKM_XP1, 284.0, 292.0, ARM_Z0 - 6.0, ARM_Z0)
    for xx, yy in TK_BOLT_PTS:
        m -= tear_z(M3T, ARM_Z0 - 6.5, ARM_Z0 + 1, xx, yy, 1.0, 0.0)   # insert pilots; print-up is +X
    m -= cyl_x(18.0, TKM_XF - 1, TKM_XP1 + 1, TK_Y, TK_Z)
    for u in TKM_U_HOLES:
        for v in (-14.0, 14.0):
            m -= cyl_x(4.5, TKM_XF - 1, TKM_XP1 + 1, TK_Y + u, TK_Z + v)
            m -= hexprism_z(7.4, 0.0, 3.4, 0, 0).rotate([0, 90, 0]).translate([TKM_XP1 - 3.4, TK_Y + u, TK_Z + v])
    return m

'''
s=s[:a]+new+s[b:]
s=s.replace('("r3_10_worm_takeup_bracket_x1.stl",             build_10, "yrear", 1)','("r3_10_worm_takeup_bracket_x1.stl",             build_10, "xface_r", 1)')
open(p,"w").write(s)
