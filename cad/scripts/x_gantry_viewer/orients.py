import sys, numpy as np
sys.path.insert(0, "project files")
import build_rev3 as B
from r3_lib import *
m = B.build_10(); eng = to_tm(m)
for o in B.ROT:
    tm, b0 = B._orient(eng, o)
    print(o, np.round(tm.extents,1), B.check_overhangs(tm))
