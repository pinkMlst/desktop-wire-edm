s=open("build_rev3.py").read()
R=[("    m -= cyl_y(9.0, cy - 23, cy - 15.9, 10.0, 45.0)\n","    m -= tear_y(9.0, cy - 23, cy - 15.9, 10.0, 45.0, 1.0, 0.0)   # teardrop toward print-up +X\n"),
("        m -= cyl_y(M3, cy - 23, cy - 15, xx, zz)\n","        m -= tear_y(M3, cy - 23, cy - 15, xx, zz, 1.0, 0.0)   # horizontal in print, teardrop toward +X\n"),
("        m -= cyl_z(M3, 38, 43, xx, cy - 10)\n","        m -= tear_z(M3, 38, 43, xx, cy - 10, 1.0, 0.0)   # horizontal in print, teardrop toward +X\n"),
("    m -= cyl_x(9.0, 165.9, 173.0, YB, 173.0)\n","    m -= tear_x(9.0, 165.9, 173.0, YB, 173.0, 1.0, 0.0)   # teardrop toward print-up +Y\n"),
("        m -= tear_x(M3, 165.0, 173.0, yy, zz, 0.0, 1.0)\n","        m -= tear_x(M3, 165.0, 173.0, yy, zz, 1.0, 0.0)   # horizontal in print, teardrop toward print-up +Y\n"),
("        m -= cyl_z(M3, PL_Z1 - 1, 171.0, XC + 10.0, yy)\n","        m -= tear_z(M3, PL_Z1 - 1, 171.0, XC + 10.0, yy, 0.0, 1.0)   # horizontal in print, teardrop toward +Y\n")]
for a,b in R:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open("build_rev3.py","w").write(s); print("ok")
