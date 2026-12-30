import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from build_rev3 import *
from r3_lib import *

def slices(man, axis, vals):
    """return list of (val, polygons as Nx2 arrays in the other two coords) using manifold slice"""
    out=[]
    for v in vals:
        cs = man.slice(v) if axis==2 else None
        out.append(cs)
    return out

def draw(ax, man, view, title, xlim=None, ylim=None, grid=2.0):
    # view: 'top' (look -Z, axes X,Y), 'side' (look -X, axes Y,Z), 'front' (look +Y, axes X,Z)
    t = to_tm(man)
    if view=='top':
        # project all triangles onto XY
        tri = t.triangles[:,:,[0,1]]; a,b='X','Y'
    elif view=='side':
        tri = t.triangles[:,:,[1,2]]; a,b='Y','Z'
    else:
        tri = t.triangles[:,:,[0,2]]; a,b='X','Z'
    ax.add_collection(PolyCollection(tri, facecolor='#d9b26f', edgecolor='none'))
    # feature edges
    ang = t.face_adjacency_angles
    sharp = ang > np.radians(20)
    edges = t.face_adjacency_edges[sharp]
    segs=[]
    for e in edges:
        p = t.vertices[e]
        if view=='top': segs.append(p[:,[0,1]])
        elif view=='side': segs.append(p[:,[1,2]])
        else: segs.append(p[:,[0,2]])
    from matplotlib.collections import LineCollection
    ax.add_collection(LineCollection(segs, colors='k', linewidths=0.6))
    lo = tri.reshape(-1,2).min(0); hi = tri.reshape(-1,2).max(0)
    ax.set_xlim(*(xlim or (lo[0]-2, hi[0]+2))); ax.set_ylim(*(ylim or (lo[1]-2, hi[1]+2)))
    ax.set_aspect('equal'); ax.set_title(title, fontsize=9)
    ax.set_xlabel(a); ax.set_ylabel(b)
    ax.xaxis.set_major_locator(plt.MultipleLocator(grid)); ax.yaxis.set_major_locator(plt.MultipleLocator(grid))
    ax.grid(True, lw=0.3, alpha=0.6); ax.tick_params(labelsize=6)

d = build_08d(); c = build_08c()
fig, axs = plt.subplots(2,3, figsize=(20,13))
draw(axs[0,0], d, 'top', 'r3_08d top', xlim=(120,215))
draw(axs[0,1], d, 'side', 'r3_08d side (+X view)', xlim=(175,230))
draw(axs[0,2], d, 'front', 'r3_08d front (from -Y)', xlim=(120,180), ylim=(184,232))
draw(axs[1,0], c, 'top', 'r3_08c top', )
draw(axs[1,1], c, 'side', 'r3_08c side')
draw(axs[1,2], c, 'front', 'r3_08c front')
plt.tight_layout(); plt.savefig('_rev36b/before_ortho.png', dpi=110)
