import re
p="build_rev3.py"; s=open(p).read()

# ---- r3_08d: trim + taper/round nose, notch for upright motor ----
old='    m -= wire_fan(False)                                                  # underside channel for the supply wire\n    return m\n'
assert s.count(old)==1
new='''    m -= wire_fan(False)                                                  # underside channel for the supply wire
    # Rev 3.5: trim the front nose (was Y 130) back to Y 179.5, just ahead of the r3_08c top plate (Y 181.5) and its bolts (Y 186, 198);
    # side profile tapers from full 40 mm height at Y 222 down to Z 206 at the nose, with a rounded nose (R 6 about Y 185.5, Z 200).
    prof = [(120.0, 187.0), (179.5, 187.0), (179.5, 200.0)]
    for k in range(1, 17):
        a = math.pi - k * (math.pi / 2) / 16
        prof.append((185.5 + 6.0 * math.cos(a), 200.0 + 6.0 * math.sin(a)))
    prof += [(222.0, 228.0), (222.0, 236.0), (120.0, 236.0)]
    m = m ^ prism_yz(prof, 120.0, 180.0)
    # Rev 3.5: side notch in the left wall (open to -X and to the top) for the upright 5840-31ZY motor cylinder
    # (X 103.2..134.2, Y 251.7..282.7, Z 188..250); 1.6 mm side clearance, 1.5 mm in Y; leaves >= 3.9 mm of wall beside the wire channel.
    m -= box(124.0, 135.8, 250.2, 284.2, 187.0, 229.0)
    return m
'''
s=s.replace(old,new)

# ---- r3_09d: lateral wire capture lips ----
old9='''    d = Manifold.cylinder(1.5, 13.0, 13.0, SEG) + Manifold.cylinder(0.3, 5.5, 5.5, SEG).translate([0, 0, 1.5])
    d -= Manifold.cylinder(3, 4.2, 4.2, SEG).translate([0, 0, -1])
    return d'''
assert s.count(old9)==1
new9='''    d = Manifold.cylinder(1.5, 13.0, 13.0, SEG) + Manifold.cylinder(0.3, 5.5, 5.5, SEG).translate([0, 0, 1.5])
    # Rev 3.5: cheek lip over the ceramic outer race (bearing OD r 11.0), ID r 11.5 (0.5 radial clearance), reaching 3.0 mm past the
    # flange inner face, leaving a 1.0 mm wire channel at X 149.5..150.5. Lip points up in print (+Z), no supports.
    d += Manifold.cylinder(3.0, 13.0, 13.0, SEG).translate([0, 0, 1.5]) - Manifold.cylinder(3.2, 11.5, 11.5, SEG).translate([0, 0, 1.4])
    d -= Manifold.cylinder(6, 4.2, 4.2, SEG).translate([0, 0, -1])
    return d'''
s=s.replace(old9,new9)

# ---- r3_10 for upright motor ----
i=s.index("# ---- Rev 3.4: r3_10 for the 5840-31ZY")
j=s.index("def build_15():")
new10='''# ---- Rev 3.5: r3_10 for the 5840-31ZY rotated 90 deg so the motor cylinder points straight UP ----
# Shaft axis stays along X at (TK_Y, TK_Z). Gearbox 58 tall (Z), 39.5 along Y, 26.7 along X; mounting-boss plane on +X at X = TKM_XF.
TKM_XF = 134.0                      # mounting-boss contact plane
TKM_XP1 = 139.6                     # plate +X face (5.6 mm plate)
def build_10():
    """Rev 3.5 take-up bracket for the upright 5840-31ZY (motor cylinder up, Z 188..250, passing through a side notch in r3_08d).
    Vertical side plate X 134.0..139.6 (motor mounting face on -X), Y 240..292, Z 123..188, plus the 6 mm top flange under r3_08d
    (X 110..139.6, Y 284..292) held by the two existing M3 screws. 4 x M4 clearance on the rotated 40 x 28 pattern: Y TK_Y +-14,
    Z TK_Z - 11 and TK_Z + 29, hex nut pockets (AF 7.4, 3.4 deep) on the +X face; dia 18 shaft / bearing-boss clearance.
    Prints with the +X face on the bed (xface_r); nut pocket roofs are short bridges."""
    m = box(TKM_XF, TKM_XP1, 240.0, 292.0, 123.0, ARM_Z0)
    m += box(110.0, TKM_XP1, 284.0, 292.0, ARM_Z0 - 6.0, ARM_Z0)
    for xx, yy in TK_BOLT_PTS:
        m -= tear_z(M3T, ARM_Z0 - 6.5, ARM_Z0 + 1, xx, yy, 1.0, 0.0)
    m -= cyl_x(18.0, TKM_XF - 1, TKM_XP1 + 1, TK_Y, TK_Z)
    for dy in (-14.0, 14.0):
        for dz in (-11.0, 29.0):
            m -= cyl_x(4.5, TKM_XF - 1, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz)
            m -= hexprism_z(7.4, 0.0, 3.4, 0, 0).rotate([0, 90, 0]).translate([TKM_XP1 - 3.4, TK_Y + dy, TK_Z + dz])
    return m

'''
s=s[:i]+new10+s[j:]
if "\nimport math" not in s and not re.search(r"^import .*math", s, re.M):
    s="import math\n"+s
open(p,"w").write(s)
print("ok")
