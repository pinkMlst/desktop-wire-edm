import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from build_rev3 import *
from r3_lib import *
for nm, fn in (("08d", build_08d), ("08c", build_08c)):
    m = fn(); t = to_tm(m)
    print(nm, "bounds", np.round(t.bounds,2).tolist(), "vol", round(t.volume,1))
    # sections
    for z in ([188.5, 190, 193.4, 196, 199.5] if nm=="08d" else [96.5, 99.5, 101, 120, 160, 170, 184]):
        s = t.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
        if s is None: continue
        p2,_ = s.to_2D() if hasattr(s,'to_2D') else s.to_planar()
        print("  Z",z, "polys", [np.round(np.array(p.exterior.coords),2).tolist() for p in p2.polygons_full])
