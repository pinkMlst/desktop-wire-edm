import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc, takeup34 as T
from r3_lib import *
S=sc.build("plate")
a=to_tm(S["p08d"].man)
for yy in (230, 250, 256, 267, 278, 285):
    s=a.section([0,1,0],[0,yy,0])
    for e in s.discrete:
        e=np.array(e)
        pts=sorted(set((round(x,1),round(z,1)) for x,z in e[:,[0,2]]))
        print("y",yy,pts)
for n in ("p08d","p08","p08f"):
    print(n,[round(float(v),1) for v in S[n].man.bounding_box()])
