
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
probe = box(XC-0.4, XC+0.4, 170, 311, 179.6, 180.4)
probe2 = box(XC+5, 300, 310.6, 311.4, 179.6, 180.4)   # run line (right of carriage)
for n, it in S.items():
    if n.startswith("_"): continue
    for tag, pr in (("path", probe), ("run", probe2)):
        v = (it.man ^ pr).volume()
        if v > 1e-6: print(tag, n, round(v,3))
print("done")
