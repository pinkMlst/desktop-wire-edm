s=open("build_rev3.py").read()
a="    for xx in (0.0, 20.0):\n        m -= cyl_z(M3, 38, 43, xx, cy - 10)\n"
assert s.count(a)==1
s=s.replace(a,"    m -= cyl_y(9.0, cy - 16.01, cy - 3.9, 10.0, 45.0)   # Rev 3.3h fix: dia 9.0 screw groove through the foot top (screw dia 8 reaches Z 41, foot top Z 42); 2.0 mm floor left\n"+a)
a="    for yy in (YB - 10, YB + 10):\n        m -= cyl_z(M3, PL_Z1 - 1, 171.0, XC + 10.0, yy)\n"
assert s.count(a)==1
s=s.replace(a,"    m -= cyl_x(9.0, 153.9, 166.01, YB, 173.0)   # Rev 3.3h fix: dia 9.0 screw groove through the foot top (screw dia 8 reaches Z 169, foot top Z 170); 2.0 mm floor left\n"+a)
open("build_rev3.py","w").write(s)
print("ok")
