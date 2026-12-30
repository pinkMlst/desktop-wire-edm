import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for n in ("wire_return","wire_cut","brg_front"):
    t=to_tm(S[n].man); v=t.vertices
    v=v[(v[:,1]>165)&(v[:,1]<197)&(v[:,2]<32)]
    r=np.hypot(v[:,1]-181.0, v[:,2]-17.5)
    print(n, len(v), "r", np.round(np.unique(np.round(r,2)),2)[:20], "x", np.unique(np.round(v[:,0],2)))
print("overlap ret^brg", (S["wire_return"].man ^ S["brg_front"].man).volume())
