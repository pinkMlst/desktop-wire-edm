import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
a=to_tm(S["p08d"].man)
for yy in [180,186,198,215,230,250,267,285]:
    print("Y",yy)
    for z in np.arange(227.5,187.5,-2.0):
        row=""
        for x in np.arange(126.5,174,1.0):
            row += "#" if a.contains([[x,yy,z]])[0] else "."
        print(f"{z:6.1f} {row}")
