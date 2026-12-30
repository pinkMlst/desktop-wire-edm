import trimesh, numpy as np
from shapely.geometry import Polygon
m=trimesh.load("_prev_rev34/r3_08f_spool_cradle_x1.stl")
print(m.bounds.round(2).tolist())
for z in (5.8, 6.17, 6.6):
    s=m.section([0,0,1],[0,0,z])
    print(z,[(np.array(e)[:,:2].min(0).round(1).tolist(), np.array(e)[:,:2].max(0).round(1).tolist()) for e in s.discrete])
