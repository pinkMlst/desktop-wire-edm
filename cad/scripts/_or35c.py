import trimesh, numpy as np
from shapely.geometry import Polygon
for f in ["/tmp/o35r.stl"]:
    m=trimesh.load(f)
    for z in (5.77, 9.37, 41.7, 42.17, 95.37, 107.37):
        s=m.section([0,0,1],[0,0,z])
        out=[]
        for e in s.discrete:
            p=np.array(e)[:,:2]; out.append((p.min(0).round(1).tolist(), p.max(0).round(1).tolist(), round(Polygon(p).area,1)))
        print(z, out)
