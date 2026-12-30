import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
a=to_tm(S["p08d"].man)
# side profile: section at x=150 and x=136
for xx in (136.0, 150.0, 165.0):
    s=a.section([1,0,0],[xx,0,0])
    for e in s.discrete:
        e=np.array(e)
        pts=[(round(y,1),round(z,1)) for y,z in e[:,[1,2]]]
        print("x",xx,pts)
c=to_tm(S["p08c"].man)
s=c.section([1,0,0],[150,0,0])
for e in s.discrete:
    e=np.array(e); print("08c x150",[(round(y,1),round(z,1)) for y,z in e[:,[1,2]]])
for n in ("pul_F3","bolt_F3","nozzle_guide"):
    print(n,[round(float(v),1) for v in S[n].man.bounding_box()])
