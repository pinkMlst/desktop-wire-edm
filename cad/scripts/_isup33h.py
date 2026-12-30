import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from shapely.geometry import Polygon
name=sys.argv[1]; off=float(sys.argv[2]) if len(sys.argv)>2 else 0.17
m=trimesh.load(name)
def lay(z):
    s=m.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
    if s is None: return None
    rings=[Polygon(np.asarray(e)[:,:2]).buffer(0) for e in s.discrete if len(e)>3]
    g=None
    for r in sorted(rings,key=lambda r:-r.area):
        if g is None: g=r
        elif g.contains(r.representative_point()): g=g.symmetric_difference(r).buffer(0)
        else: g=g.union(r)
    return g
zs=np.arange(m.bounds[0][2]+off, m.bounds[1][2], 0.4)
prev=None; nflag=0; nunsup=0
for z in zs:
    g=lay(z)
    if prev is not None and g is not None:
        br=g.difference(prev.buffer(0.5))
        for part in (br.geoms if hasattr(br,'geoms') else [br]):
            if part.area>1.0:
                nflag+=1
                # real support: fraction of this new region lying over material of the previous layer
                sup=part.intersection(prev).area/part.area
                # also check connectivity: does part touch previous layer footprint (within 0.05)?
                touch=part.buffer(0.05).intersects(prev)
                if sup<0.5: nunsup+=1
                print(f"  z={z:.2f} area={part.area:.1f} frac_over_prev_layer={sup:.2f} touches_prev={touch}")
    prev=g
print(name,"flags",nflag,"flags_with_<50pct_support_below",nunsup)
