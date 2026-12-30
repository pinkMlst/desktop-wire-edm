import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
S=sc.build("plate")
body,lugs=E.res_local()
names=[n for n in S if not n.startswith("_") and not n.startswith("res") and n not in ("railY","p04_Y")]
rows=[]
for th in np.arange(-90,90.1,5):
  for cx in np.arange(28,54.1,1.0):
   for cy in (326.0,328.0,330.0,332.0,334.0):
    R=(body+lugs).rotate([0,0,float(th)]).translate([float(cx),float(cy),20.0])
    ov=0; who=[]
    for b in names:
        o=R^S[b].man
        if o.volume()>0.01: ov+=o.volume(); who.append(b)
    c,s=np.cos(np.radians(th)),np.sin(np.radians(th))
    ears=[(cx+ex*c-ey*s, cy+ex*s+ey*c) for ex,ey in ((-20,-10.75),(20,10.75))]
    slot=all(326.5<=e[1]<=333.5 for e in ears)
    rows.append((round(ov,1),slot,float(th),float(cx),cy,who))
rows.sort(key=lambda r:(not r[1], r[0]))
print("best with ears in slot:")
for r in [r for r in rows if r[1]][:8]: print(r)
print("best regardless of slot:")
for r in rows[:8]: print(r)
