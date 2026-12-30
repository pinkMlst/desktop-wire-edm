import trimesh, numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
m=trimesh.load("/tmp/o35r.stl")
def lay(z):
    s=m.section([0,0,1],[0,0,z])
    rings=[Polygon(np.asarray(e)[:,:2]).buffer(0) for e in s.discrete if len(e)>3]
    g=None
    for r in sorted(rings,key=lambda r:-r.area):
        if g is None: g=r
        elif g.contains(r.representative_point()): g=g.symmetric_difference(r).buffer(0)
        else: g=g.union(r)
    return g
for z in (5.77,9.37,42.17,95.37,107.37):
    g=lay(z); p=lay(z-0.4)
    br=g.difference(p.buffer(0.5))
    for part in (br.geoms if hasattr(br,'geoms') else [br]):
        if part.area>1.0:
            b=part.bounds
            print(z, "print xy", [round(v,1) for v in b], "area", round(part.area,1), "| eng X", round(b[0]+126,1), round(b[2]+126,1), "eng Z", round(b[1]+188,1), round(b[3]+188,1), "eng Y", round(292-z,1))
