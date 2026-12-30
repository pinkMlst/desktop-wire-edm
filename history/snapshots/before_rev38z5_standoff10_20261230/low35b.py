import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for n in ("wire_cut","wire_return"):
    t=to_tm(S[n].man)
    print(n, "gap to brg", round(S[n].man.min_gap(S["brg_front"].man, 5.0),3))
    s=t.section([1,0,0],[150,0,0])
    if s:
        pts=np.vstack([np.array(e) for e in s.discrete])
        print("  x-section y",round(pts[:,1].min(),2),round(pts[:,1].max(),2),"z",round(pts[:,2].min(),2),round(pts[:,2].max(),2))
    s=t.section([0,0,1],[0,0,6.5])
    if s:
        pts=np.vstack([np.array(e) for e in s.discrete])
        print("  z6.5 x",round(pts[:,0].min(),2),round(pts[:,0].max(),2))
# return wire path: sample sections
t=to_tm(S["wire_return"].man)
for yy in (170, 175, 181, 190, 200, 270):
    s=t.section([0,1,0],[0,yy,0])
    if s is None: continue
    pts=np.vstack([np.array(e) for e in s.discrete])
    print("ret y",yy,"z",round(pts[:,2].min(),2),round(pts[:,2].max(),2),"x",round(pts[:,0].min(),2),round(pts[:,0].max(),2))
