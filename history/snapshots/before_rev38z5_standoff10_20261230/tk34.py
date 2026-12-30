import sys; sys.path.insert(0,"project files")
from _m5840 import *
import scene_rev3 as sc
import numpy as np
mode=sys.argv[1]; pose=sys.argv[2] if len(sys.argv)>2 else "plate"
S=sc.build(pose)
xf=float(sys.argv[3]) if len(sys.argv)>3 else 135.5
sgn=1.0 if mode=="fwd" else -1.0
P=motor5840(xf,sgn)
allm=None
for v in P.values(): allm=v if allm is None else allm+v
for n,it in sorted(S.items()):
    if n.startswith("_"): continue
    v=(allm^it.man).volume()
    if v>0.01:
        which=[k for k,p in P.items() if (p^it.man).volume()>0.01]
        print("OVERLAP",n,round(v,1),which)
print("bbox all",[round(a,2) for a in allm.bounding_box()])
# nearest clearances
for n,it in sorted(S.items()):
    if n.startswith("_"): continue
    g=allm.min_gap(it.man,12.0)
    if g<12.0 and (allm^it.man).volume()<0.01: print("gap",n,round(g,2))
