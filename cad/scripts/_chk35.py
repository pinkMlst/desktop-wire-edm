import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for n in ("p08d","p10","motor_take","shaft_take","spool_take","p09d_A","p09d_B"):
    print(n,[round(float(v),2) for v in S[n].man.bounding_box()])
for a in ("motor_take","shaft_take","spool_take","p10"):
    for n,it in S.items():
        if n.startswith("_") or n in ("motor_take","shaft_take","spool_take","p10"): continue
        v=(S[a].man ^ it.man).volume()
        if v>0.01: print("overlap",a,n,round(v,1))
        else:
            g=S[a].man.min_gap(it.man,2.0)
            if g<2.0: print("gap",a,n,round(g,2))
for a in ("p09d_A","p09d_B"):
    for n,it in S.items():
        if n.startswith("_") or n==a: continue
        v=(S[a].man ^ it.man).volume()
        if v>0.01: print("overlap",a,n,round(v,2))
        else:
            g=S[a].man.min_gap(it.man,1.0)
            if g<1.0: print("gap",a,n,round(g,3))
