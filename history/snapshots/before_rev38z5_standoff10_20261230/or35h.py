import sys; sys.path.insert(0,".")
import numpy as np, build_rev3 as B
from r3_lib import *
a=to_tm(B.build_08d())
for yy in (284.0, 283.0, 282.6, 282.3):
    print("Y",yy)
    for z in np.arange(227.5,187.5,-1.0):
        row=""
        for x in np.arange(126.25,174,0.5):
            row += "#" if a.contains([[x,yy,z]])[0] else "."
        print(f"{z:6.1f} {row}")
