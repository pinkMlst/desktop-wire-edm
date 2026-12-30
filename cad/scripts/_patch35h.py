p="build_rev3.py"; s=open(p).read()
old="box(xx - 6.0, xx + 6.0, H_Y1, DOWEL_Y + 6.0, PL_Z1 + 5.9, PL_Z1 + 11.0)"
assert s.count(old)==1
s=s.replace(old,"box(xx - 6.0, xx + 6.0, H_Y1, DOWEL_Y + 3.1, PL_Z1 + 5.9, PL_Z1 + 11.0)")
s=s.replace("clipped flush with the tab front (Y 300)","clipped to Y 300.0..306.6, flush with the tab front and clear of the M3 screw hole at Y 308.5")
open(p,"w").write(s); print("ok")
