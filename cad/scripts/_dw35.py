import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for n in ("p08","p08f","cscrew_f0","cscrew_f1","ctie_f0","ctie_f1","carX","railX","screwX","spool_supply","p08d","p08e"):
    print(n,[round(float(v),2) for v in S[n].man.bounding_box()])
a=to_tm(S["p08"].man); f=to_tm(S["p08f"].man)
def grid(t, yy, z0=155, z1=180):
    print(" Y",yy)
    for z in np.arange(z1-0.5,z0,-1.0):
        row=""
        for x in np.arange(126.5,174,1.0):
            row += "#" if t.contains([[x,yy,z]])[0] else "."
        print(f"{z:6.1f} {row}")
for yy in (296.0, 302.0, 308.5, 312.0):
    print("== p08"); grid(a,yy)
    print("== p08f"); grid(f,yy)
