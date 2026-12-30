import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
f=to_tm(S["p08f"].man); a=to_tm(S["p08"].man)
for yy in (304.0, 308.5, 311.5):
  for nm,t in (("p08f",f),("p08",a)):
    print("==",nm,"Y",yy)
    for z in np.arange(180.5,158.5,-1.0):
        row=""
        for x in np.arange(126.25,174,0.5):
            row += "#" if t.contains([[x,yy,z]])[0] else "."
        print(f"{z:6.1f} {row}")
