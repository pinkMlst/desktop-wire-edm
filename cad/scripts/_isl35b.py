import trimesh, numpy as np
from shapely.geometry import Polygon
m=trimesh.load("r3_08f_spool_cradle_x1.stl")
def lay(z):
    s=m.section([0,0,1],[0,0,z])
    rings=[Polygon(np.asarray(e)[:,:2]).buffer(0) for e in s.discrete if len(e)>3]
    g=None
    for r in sorted(rings,key=lambda r:-r.area):
        if g is None: g=r
        elif g.contains(r.representative_point()): g=g.symmetric_difference(r).buffer(0)
        else: g=g.union(r)
    return g
g=lay(6.17); p=lay(5.77)
br=g.difference(p.buffer(0.5))
for part in (br.geoms if hasattr(br,'geoms') else [br]):
    if part.area>1.0: print([round(v,2) for v in part.bounds], round(part.area,2))
print("g bounds", [round(v,2) for v in g.bounds])
