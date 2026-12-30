import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc, takeup34 as T
from r3_lib import *
S=sc.build("plate")
P=T.motor_parts()
def rot(m): return m.translate([0,-T.TK_Y,-T.TK_Z]).rotate([-90,0,0]).translate([0,T.TK_Y,T.TK_Z])
for k in ("gear","motor","shaft_p","shaft_m"):
    print(k,[round(float(v),1) for v in rot(P[k]).bounding_box()])
a=to_tm(S["p08d"].man)
for z in (190,):
    s=a.section([1,0,0],[132,0,0])
    for e in s.discrete:
        e=np.array(e); print("x132 loop y",e[:,1].min().round(1),e[:,1].max().round(1),"z",e[:,2].min().round(1),e[:,2].max().round(1))
# underside channel: slice y=267
for yy in (200, 240, 267, 280):
    s=a.section([0,1,0],[0,yy,0])
    pts=np.vstack([np.array(e) for e in s.discrete])
    low=pts[pts[:,2]<200]
    print("y",yy,"lowest pts z range",low[:,2].min().round(2), "x of pts below 190:", sorted(set(np.round(low[low[:,2]<190][:,0],1))))
