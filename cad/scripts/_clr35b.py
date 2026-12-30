import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc, takeup34 as T
from r3_lib import *
S=sc.build("plate")
P=T.motor_parts()
mot=P["motor"]; gb=P["gear"]
d=to_tm(S["p08d"].man)
print("cyl gap p08d", round(mot.min_gap(S["p08d"].man, 10),2), "gear gap p08d", round(gb.min_gap(S["p08d"].man,10),2))
# cylinder radial clearance to notch walls: sample
tm=to_tm(mot)
b=mot.bounding_box()
print("cyl", [round(float(v),2) for v in b])
# notch walls: find p08d material near cylinder
for yy in (251.7, 260, 267, 275, 282.7):
    xs=np.arange(134.0,140,0.05)
    ins=d.contains(np.array([[x,yy,200.0] for x in xs]))
    idx=np.where(ins)[0]
    print("y",yy,"first p08d x at z200", round(xs[idx[0]],2) if len(idx) else None)
for yy in (249.0, 250.2, 251.0, 283.5, 284.2, 285.0):
    xs=np.arange(126.0,140,0.05)
    ins=d.contains(np.array([[x,yy,200.0] for x in xs]))
    idx=np.where(ins)[0]
    print("y",yy,"first p08d x", round(xs[idx[0]],2) if len(idx) else None)
# remaining wall between notch and wire channel
a=d
yy=267
xs=np.arange(130,150,0.05)
ins=a.contains(np.array([[x,yy,193.0] for x in xs]))
runs=[];st=None
for x,i in zip(xs,ins):
    if i and st is None: st=x
    if not i and st is not None: runs.append((round(st,2),round(x,2))); st=None
print("z193 y267 solid runs",runs)
