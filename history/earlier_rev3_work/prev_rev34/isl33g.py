import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from shapely.geometry import Polygon
name=sys.argv[1]; off=0.17
m=trimesh.load("project files"+name)
zs=np.arange(m.bounds[0][2]+off, m.bounds[1][2], 0.4)
prev=None
for z in zs:
    s=m.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
    if s is None: prev=None; continue
    rings=[Polygon(np.asarray(e)[:,:2]).buffer(0) for e in s.discrete if len(e)>3]
    g=None
    for r in sorted(rings,key=lambda r:-r.area):
        if g is None: g=r
        elif g.contains(r.representative_point()): g=g.symmetric_difference(r).buffer(0)
        else: g=g.union(r)
    if prev is not None and g is not None:
        br=g.difference(prev.buffer(0.5))
        if br.area>1.0:
            for part in (br.geoms if hasattr(br,'geoms') else [br]):
                if part.area>1.0:
                    # support below: previous layer geometry near
                    print(round(z,2), round(part.area,1), [round(v,1) for v in part.bounds])
    prev=g
