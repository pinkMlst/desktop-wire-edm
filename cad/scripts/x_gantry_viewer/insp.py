import sys, numpy as np, trimesh
sys.path.insert(0, "project files")
import build_rev3 as B
from r3_lib import *
for n, f in (("08", B.build_08), ("08c", B.build_08c), ("08d", B.build_08d), ("09", B.build_09), ("10", B.build_10)):
    m = f(); t = to_tm(m)
    print(n, "bounds", np.round(t.bounds, 2).tolist(), "vol", round(t.volume, 1), "bodies", len(t.split(only_watertight=False)))
