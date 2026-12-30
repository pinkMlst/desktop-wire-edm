import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import Polygon
from shapely.ops import unary_union
def layers(path, zs):
    m=trimesh.load(path); out=[]
    for z in zs:
        s=m.section([0,0,1],[0,0,z])
        if s is None: out.append(None); continue
        rings=[Polygon(np.asarray(e)[:,:2]).buffer(0) for e in s.discrete if len(e)>3]
        g=None
        for r in sorted(rings,key=lambda r:-r.area):
            if g is None: g=r
            elif g.contains(r.representative_point()): g=g.symmetric_difference(r).buffer(0)
            else: g=g.union(r)
        out.append(g)
    return m,out
name=sys.argv[1]; zs=[float(v) for v in sys.argv[2].split(",")]
fig,axs=plt.subplots(1,len(zs),figsize=(5*len(zs),5))
for ax,z,(m,g) in zip(np.atleast_1d(axs),zs,[(None,None)]*0+[(a,b) for a,b in zip(*[[None]*len(zs),layers(name,zs)[1]])]):
    if g is None: continue
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        x,y=p.exterior.xy; ax.fill(x,y,alpha=0.5)
        for h in p.interiors:
            x,y=h.xy; ax.fill(x,y,color="white")
    ax.set_aspect("equal"); ax.set_title(f"{name[:8]} z={z}"); ax.grid(True)
plt.savefig(sys.argv[3],dpi=80)
