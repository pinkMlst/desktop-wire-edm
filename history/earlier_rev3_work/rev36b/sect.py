import sys; sys.path.insert(0,"project files")
import numpy as np
from build_rev3 import *
from r3_lib import *
from shapely.geometry import Polygon
from scipy.spatial import ConvexHull
def polys(t, origin, normal):
    s = t.section(plane_origin=origin, plane_normal=normal)
    if s is None: return []
    segs = s.vertices[s.entities[0].points] if False else None
    # use to_planar
    p2, T = s.to_planar()
    out=[]
    for p in p2.polygons_full:
        pts = np.c_[np.array(p.exterior.coords), np.zeros(len(p.exterior.coords)), np.ones(len(p.exterior.coords))]
        p3 = (np.linalg.inv(T) @ pts.T).T[:, :3]
        holes=[]
        for h in p.interiors:
            q = np.c_[np.array(h.coords), np.zeros(len(h.coords)), np.ones(len(h.coords))]
            holes.append(np.round((np.linalg.inv(T) @ q.T).T[:, :3],2).tolist())
        out.append((np.round(p3,2).tolist(), holes))
    return out
which = sys.argv[1]
t = to_tm(build_08d() if which=="08d" else build_08c())
print(which, np.round(t.bounds,2).tolist(), round(t.volume,1))
for z in map(float, sys.argv[2].split(",")):
    for ext, holes in polys(t, [0,0,z], [0,0,1]):
        # simplify exterior
        P = Polygon([(p[0],p[1]) for p in ext]).simplify(0.05)
        print(" Z",z, "ext", np.round(np.array(P.exterior.coords),2).tolist())
        for h in holes: print("     hole", [(q[0],q[1]) for q in h][::max(1,len(h)//12)])
for x in map(float, sys.argv[3].split(",")) if len(sys.argv)>3 else []:
    for ext, holes in polys(t, [x,0,0], [1,0,0]):
        P = Polygon([(p[1],p[2]) for p in ext]).simplify(0.05)
        print(" X",x, "ext(y,z)", np.round(np.array(P.exterior.coords),2).tolist())
        for h in holes: print("     hole", [(q[1],q[2]) for q in h][::max(1,len(h)//12)])
