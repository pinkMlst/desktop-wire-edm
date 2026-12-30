import sys; sys.path.insert(0,".")
import numpy as np, trimesh
import scene_rev3 as sc, takeup34 as T
from r3_lib import *
S=sc.build("plate")
P=T.motor_parts()
mot=P["gear"]+P["motor"]
R=mot.translate([0,-T.TK_Y,-T.TK_Z]).rotate([-90,0,0]).translate([0,T.TK_Y,T.TK_Z])
tm=to_tm(R)
print("motor up bbox",[round(float(v),1) for v in R.bounding_box()])
for n in ("p08d","p08","p08f","p08c","p09","wire_sup_carr","spool_supply"):
    I=R ^ S[n].man
    if I.volume()>0.001:
        print(n, round(I.volume(),1), [round(float(v),1) for v in I.bounding_box()])
    else:
        print(n, "gap", round(R.min_gap(S[n].man, 50.0),2))
# sections of p08d
a=to_tm(S["p08d"].man)
for z in (190, 200, 210, 220):
    s=a.section([0,0,1],[0,0,z])
    if s is None: continue
    for e in s.discrete:
        e=np.array(e); print("z",z,"loop x",e[:,0].min().round(1),e[:,0].max().round(1),"y",e[:,1].min().round(1),e[:,1].max().round(1))
