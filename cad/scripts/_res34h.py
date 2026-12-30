import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
S=sc.build("plate")
body,lugs=E.res_local()
names=[n for n in S if not n.startswith("_") and not n.startswith("res") and n not in ("railY","p04_Y")]
for th in (-28.3, 0.0):
  for cy in (330.0, 333.0, 336.0, 339.0, 342.0):
    best=None
    for cx in np.arange(20,62.1,1.0):
        R=(body+lugs).rotate([0,0,th]).translate([float(cx),cy,20.0])
        ov=0; who=[]
        for b in names:
            o=R^S[b].man
            if o.volume()>0.01: ov+=o.volume(); who.append(b)
        if best is None or ov<best[0]: best=(round(ov,1),float(cx),who)
    print("th",th,"cy",cy,"best",best)
