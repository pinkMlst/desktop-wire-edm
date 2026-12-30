import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
S=sc.build("plate")
body,lugs=E.res_local()
names=[n for n in S if not n.startswith("_") and not n.startswith("res")]
for th in (0.0, 180.0, -28.3, 28.3, -15.0, 15.0):
  for cx in (36.0, 41.0, 46.0):
    R=(body+lugs).rotate([0,0,th]).translate([cx,330.0,20.0])
    out=[]
    for b in names:
        o=R^S[b].man
        if o.volume()>0.01: out.append((b,round(o.volume(),1),[round(v,1) for v in o.bounding_box()]))
    c,s=np.cos(np.radians(th)),np.sin(np.radians(th))
    ears=[(round(cx+ex*c-ey*s,1), round(330+ex*s+ey*c,1)) for ex,ey in ((-20,-10.75),(20,10.75))]
    print("th",th,"cx",cx,"ears",ears,"bbox",[round(v,1) for v in R.bounding_box()],out)
