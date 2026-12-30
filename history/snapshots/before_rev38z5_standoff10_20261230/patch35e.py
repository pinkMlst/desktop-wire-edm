p="build_rev3.py"; s=open(p).read()
old="""            m -= hexprism_z(7.4, 0.0, 3.4, 0, 0).rotate([0, 90, 0]).translate([TKM_XP1 - 3.4, TK_Y + dy, TK_Z + dz])
    return m
"""
assert s.count(old)==1
new="""            m -= hexprism_z(7.4, 0.0, 3.4, 0, 0).rotate([0, 90, 0]).translate([TKM_XP1 - 3.4, TK_Y + dy, TK_Z + dz])
    # Rev 3.5: the upright gearbox top (Z 188) reaches Y 286.9, so the top flange is cut back to Y 287.3 in front of the two M3 screws (Y 288)
    m -= box(109.0, TKM_XP1 + 0.1, 283.0, 287.3, ARM_Z0 - 6.5, ARM_Z0 - 0.0)
    m -= wire_fan(True, mx=3.0, mz=3.0)          # supply-wire fan relief, gable roof for print-up +X
    return m
"""
s=s.replace(old,new)
open(p,"w").write(s); print("ok")
