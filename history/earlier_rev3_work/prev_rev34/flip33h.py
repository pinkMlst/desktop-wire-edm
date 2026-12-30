s=open("build_rev3.py").read()
a='("r3_05b_y_nut_tower_x1.stl",                    build_05b, "xface", 1)'
assert s.count(a)==1
s=s.replace(a,'("r3_05b_y_nut_tower_x1.stl",                    build_05b, "xface_r", 1)')
a=s[s.index("def build_05b():"):s.index("# ================= 06")]
b=a.replace("tear_y(9.0, cy - 23, cy - 15.9, 10.0, 45.0, 1.0, 0.0)   # teardrop toward print-up +X","tear_y(9.0, cy - 23, cy - 15.9, 10.0, 45.0, -1.0, 0.0)   # teardrop toward print-up -X (X-max face on bed)")
b=b.replace("tear_y(M3, cy - 23, cy - 15, xx, zz, 1.0, 0.0)   # horizontal in print, teardrop toward +X","tear_y(M3, cy - 23, cy - 15, xx, zz, -1.0, 0.0)   # horizontal in print, teardrop toward print-up -X")
old=b[b.index("        if xx == 0.0:"):b.index("    return m")]
b=b.replace(old,"        m -= tear_z(M3, 38, 43, xx, cy - 10, -1.0, 0.0)   # horizontal in print, teardrop toward print-up -X (away from the thin X 22.3 side)\n")
assert b!=a
s=s.replace(a,b)
open("build_rev3.py","w").write(s); print("ok")
