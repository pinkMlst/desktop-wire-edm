import trimesh, numpy as np
from shapely.geometry import Polygon
m=trimesh.load("r3_08d_upper_arm_x1.stl")
for z in (0.05, 1.0, 3.0, 5.0, 5.6, 5.77, 6.5, 8.0, 9.37):
    s=m.section([0,0,1],[0,0,z])
    out=[]
    for e in s.discrete:
        p=np.array(e)[:,:2]; out.append(([round(v+126,1) for v in p.min(0)], [round(v+126,1) for v in p.max(0)], round(Polygon(p).area,1)))
    print(z, "Y", round(292-z,2), out)
