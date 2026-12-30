import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
S=sc.build("plate")
body,lugs=E.res_local()
names=[n for n in S if not n.startswith("_") and not n.startswith("res") and n not in ("railY","p04_Y")]
for th in (0.0, -10.0, 10.0, -20.0, 20.0):
  ok=[]
  for cy in (328.0,330.0,332.0,334.0):
    for cx in np.arange(16,60.1,1.0):
        R=(body+lugs).rotate([0,0,th]).translate([float(cx),cy,20.0])
        ov=sum((R^S[b].man).volume() for b in names)
        if ov<0.01: ok.append((float(cx),cy,[round(v,1) for v in R.bounding_box()]))
  print("th",th,"clear positions (cx,cy):",[(o[0],o[1]) for o in ok])
  if ok: print("   example bbox",ok[len(ok)//2])
