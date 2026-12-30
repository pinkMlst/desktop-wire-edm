import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for n in ("brg_front","p09d_A","p09d_B","p09","wire_cut","wire_return","bolt_front","utable","blank","clamp0","clamp1"):
    print(n,[round(float(v),2) for v in S[n].man.bounding_box()], S[n].label[:80] if hasattr(S[n],"label") else "")
# section of flange A through its axis plane z=17.5
for n in ("p09d_A","p09d_B","brg_front"):
    t=to_tm(S[n].man)
    s=t.section([0,0,1],[0,0,17.5])
    pts=np.vstack([np.array(e) for e in s.discrete])
    print(n,"section z17.5 x",sorted(set(np.round(pts[:,0],2))),"y",round(pts[:,1].min(),2),round(pts[:,1].max(),2))
    s=t.section([0,1,0],[0,181,0])
    pts=np.vstack([np.array(e) for e in s.discrete])
    print(n,"section y181 x",sorted(set(np.round(pts[:,0],2))),"z",round(pts[:,2].min(),2),round(pts[:,2].max(),2))
# neighbours near lower bearing
b=S["brg_front"].man.bounding_box()
for n,it in S.items():
    if n.startswith("_"): continue
    bb=it.man.bounding_box()
    if bb[0]<b[3]+15 and bb[3]>b[0]-15 and bb[1]<b[4]+15 and bb[4]>b[1]-15 and bb[2]<b[5]+15 and bb[5]>b[2]-15:
        print("near",n,[round(float(v),1) for v in bb])
