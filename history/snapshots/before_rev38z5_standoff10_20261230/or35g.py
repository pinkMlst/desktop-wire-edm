import trimesh, numpy as np
from shapely.geometry import Polygon
m=trimesh.load("r3_08d_upper_arm_x1.stl")
for z in (7.5, 8.5, 9.0, 9.3, 9.37, 9.8, 10.5):
    s=m.section([0,0,1],[0,0,z])
    out=[]
    for e in s.discrete:
        p=np.array(e)[:,:2]; out.append((p.min(0).round(1).tolist(), p.max(0).round(1).tolist(), round(Polygon(p).area,1)))
    print(z, "Y", round(292-z,2), out)
