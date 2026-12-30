p="build_rev3.py"; s=open(p).read()
old="        m += cyl_z(9.5, PL_Z1 + 5.9, PL_Z1 + 11.0, xx, DOWEL_Y)\n"
assert s.count(old)==1
s=s.replace(old,"        m += cyl_z(9.5, PL_Z1 + 5.9, PL_Z1 + 11.0, xx, DOWEL_Y) ^ box(xx - 6.0, xx + 6.0, H_Y1, DOWEL_Y + 6.0, PL_Z1 + 5.9, PL_Z1 + 11.0)   # clipped flush with the tab front (Y 300)\n")
open(p,"w").write(s); print("ok")
