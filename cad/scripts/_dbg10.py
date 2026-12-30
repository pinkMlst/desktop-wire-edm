import trimesh, numpy as np
from shapely.geometry import Polygon
m=trimesh.load("project files")
for z in (2.1,2.5,2.9):
    s=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
    for e in s.discrete:
        e=np.asarray(e)[:,:2]; P=Polygon(e); print(z,len(e),round(P.area,1),P.is_valid,[round(v,1) for v in P.bounds])
print("faces watertight",m.is_watertight, "euler",m.euler_number)
