import re
D="project files"
def mir(m): return m.mirror([1,0,0]).translate([300.0,0,0])
# build_rev3
p=D+"build_rev3.py"; s=open(p).read()
s=s.replace('''    m -= cyl_z(M3T, 41, 54, TB_X0 + LEG_W / 2, cy + dy)   # leg bottom pilots (screw up through table ledge)
    return m
''','''    m -= cyl_z(M3T, 41, 54, TB_X0 + LEG_W / 2, cy + dy)   # leg bottom pilots (screw up through table ledge)
    return m.mirror([1, 0, 0]).translate([300.0, 0, 0])   # Rev 3.4 Option 2: mirrored left-right onto bar_R
''',1)
s=s.replace('''    m -= tear_z(M3, 38, 43, xx, cy - 10, -1.0, 0.0)   # horizontal in print, teardrop toward print-up -X (away from the thin X 22.3 side)
    return m
''','''    m -= tear_z(M3, 38, 43, xx, cy - 10, -1.0, 0.0)   # horizontal in print, teardrop toward print-up -X (away from the thin X 22.3 side)
    return m.mirror([1, 0, 0]).translate([300.0, 0, 0])   # Rev 3.4 Option 2: mirrored left-right onto bar_R
''',1)
s=s.replace('("r3_05b_y_nut_tower_x1.stl",                    build_05b, "xface_r", 1)','("r3_05b_y_nut_tower_x1.stl",                    build_05b, "xface", 1)')
open(p,"w").write(s)
print(s.count("Rev 3.4 Option 2"), "xface" )
