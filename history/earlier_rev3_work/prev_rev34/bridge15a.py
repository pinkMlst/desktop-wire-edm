
import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from shapely.ops import unary_union
from shapely.geometry import Polygon
name = sys.argv[1] if len(sys.argv)>1 else "r3_15a_uno_enclosure_base_x1.stl"
m = trimesh.load("project files"+name)
zs = np.arange(m.bounds[0][2]+float(sys.argv[2]) if len(sys.argv)>2 else m.bounds[0][2]+0.1, m.bounds[1][2], 0.4)
prev=None; out=[]
for z in zs:
    s = m.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
    if s is None: prev=None; continue
    polys,_ = s.to_planar(to_2D=np.eye(4)) if False else (None,None)
    p2 = s.to_2D()[0] if False else s
    # build shapely polygons from section paths
    rings=[Polygon(np.asarray(e)[:,:2]).buffer(0) for e in s.discrete if len(e)>3]
    # even-odd union
    g=None
    for r in sorted(rings,key=lambda r:-r.area):
        if g is None: g=r
        elif g.contains(r.representative_point()) and not any(False for _ in []): g=g.symmetric_difference(r).buffer(0)
        else: g=g.union(r)
    if prev is not None and g is not None:
        br = g.difference(prev.buffer(0.5))
        if br.area>1.0:
            for part in (br.geoms if hasattr(br,'geoms') else [br]):
                if part.area>1.0: out.append((round(z,1), round(part.area,1), [round(v,1) for v in part.bounds]))
    prev=g
print(name, "bridge/overhang islands:", len(out))
for o in out[:25]: print(o)
