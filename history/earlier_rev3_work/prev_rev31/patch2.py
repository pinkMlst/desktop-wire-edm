
import re
p='project files'
s=open(p).read()
# remove gussets under bridges
s=s.replace("    m += prism_xz([(22.5, 90), (22.5, 106), (30.5, 106), (30.5, 90)], cy - 24, cy + 24)  # no-op overlap keeps one body\n","")
s=s.replace("    m += prism_xz([(30.5, 90), (30.5, 106), (45.0, 106)], cy - 24, cy + 24)               # 45deg-ish gusset under bridge\n","")
s=s.replace("    m += prism_xz([(285.0, 106), (285.0, 90), (299.5, 106)], cy - 30, cy + 30)\n","")
# nut tower foot groove (Y)
s=s.replace("    m -= cyl_y(10.4, cy - 4, cy + 4, 10.0, 45.0)\n","    m -= cyl_y(10.4, cy - 4, cy + 16, 10.0, 45.0)\n")
s=s.replace("    m -= cyl_x(10.4, XC - 4, XC + 4, YB, 173.0)\n","    m -= cyl_x(10.4, XC - 4, XC + 16, YB, 173.0)\n")
# gusset hanger->plate stops before the car
s=s.replace("[(H_Y1, 150.0), (H_Y1 + 30.0, PL_Z0), (H_Y1, PL_Z0)]","[(H_Y1, 150.0), (275.0, PL_Z0), (H_Y1, PL_Z0)]")
# strip b / box positions
s=s.replace('("r3_02b_rear_standoff_strip_100mm_x1.stl",      lambda: build_strip(185.0, 285.0), "xface", 1)','("r3_02b_rear_standoff_strip_100mm_x1.stl",      lambda: build_strip(170.0, 270.0), "xface", 1)')
open(p,'w').write(s)
p='project files'
s=open(p).read()
s=s.replace('B.build_strip(185.0, 285.0)','B.build_strip(170.0, 270.0)')
s=s.replace('(235.0, 310.0, 138.0)','(219.6, 310.0, 138.0)').replace('(235.0, 310.0+47.0+3.0, 138.0)','(219.6, 310.0+47.0+3.0, 138.0)')
s=s.replace('enumerate((110.0, 220.0))','enumerate((87.0, 246.0))')
s=s.replace('hexprism_z(5.5, 34.0, 36.4, xc, yt + 7.0) - cyl_z(3.0, 33, 38, xc, yt + 7.0)','(hexprism_z(5.5, 34.0, 36.4, 0, 0).rotate([0,0,30]).translate([xc, yt + 7.0, 0])) - cyl_z(3.0, 33, 38, xc, yt + 7.0)')
s=s.replace(' ("beam","railX"),',' ("beam","railX"),("clamp0","cjack0"),("clamp1","cjack1"),')
open(p,'w').write(s)
p='project files'
s=open(p).read()
s=s.replace('            if kind[o] == "wire": return True','            if kind[o] == "wire": return True\n            if o == "p09b": return True')
open(p,'w').write(s)
