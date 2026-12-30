import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
f=to_tm(S["p08f"].man)
for zz in (168, 170, 172.5, 174, 176):
    print("Z",zz)
    for yy in np.arange(300.5,314,1.0):
        row=""
        for x in np.arange(126.25,150,0.5):
            row += "#" if f.contains([[x,yy,zz]])[0] else "."
        print(f"{yy:6.1f} {row}")
