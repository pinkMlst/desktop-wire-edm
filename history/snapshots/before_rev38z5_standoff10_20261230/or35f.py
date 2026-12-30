import sys; sys.path.insert(0,".")
import numpy as np, build_rev3 as B
from r3_lib import *
a=to_tm(B.build_08d())
print(a.bounds.round(2).tolist())
for yy in (291.5, 289.0, 287.0, 286.0, 284.5):
    print("Y",yy)
    for z in np.arange(227.5,187.5,-2.0):
        row=""
        for x in np.arange(126.5,174,1.0):
            row += "#" if a.contains([[x,yy,z]])[0] else "."
        print(f"{z:6.1f} {row}")
