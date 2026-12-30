import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
S=sc.build("plate")
body,lugs=E.res_local()
names=[n for n in S if not n.startswith("_") and not n.startswith("res") and n not in ("railY","p04_Y")]
for th in np.arange(-90,91,7.5):
  for cx in np.arange(30,50,1.0):
    R=(body+lugs).rotate([0,0,float(th)]).translate([float(cx),330.0,20.0])
    ov=0; who=[]
    for b in names:
        o=R^S[b].man
        if o.volume()>0.01: ov+=o.volume(); who.append(b)
    if ov<1e9:
        c,s=np.cos(np.radians(th)),np.sin(np.radians(th))
        ears=[(cx+ex*c-ey*s, 330+ex*s+ey*c) for ex,ey in ((-20,-10.75),(20,10.75))]
        slot=all(326.5<=e[1]<=333.5 for e in ears)
        if ov<0.01 and slot: print("OK th",th,"cx",cx,"ears",[(round(a,1),round(b,1)) for a,b in ears])
print("scan done")
