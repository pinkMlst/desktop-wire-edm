
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B, r3_lib as L
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

def proj(mesh, ix, iy, order_axis, flipx=False):
    tri=mesh.triangles
    order=np.argsort(tri[:,:,order_axis].mean(axis=1))
    polys=[]
    for t in tri[order]:
        xs=t[:,ix].copy(); ys=t[:,iy].copy()
        if flipx: xs=-xs
        polys.append(np.c_[xs, ys])
    return polys

c=L.to_tm(B.build_08c())
d=L.to_tm(B.build_08d())
fig,axs=plt.subplots(1,3,figsize=(16,6))
# top
axs[0].add_collection(PolyCollection(proj(d,0,1,2), facecolor='#4aa3df', edgecolor='none', alpha=0.9))
axs[0].add_collection(PolyCollection(proj(c,0,1,2), facecolor='#2ca02c', edgecolor='none', alpha=0.75))
axs[0].set_xlim(134,166); axs[0].set_ylim(160,212); axs[0].set_aspect('equal'); axs[0].set_title('top'); axs[0].grid(True)
# side, looking -X so Y decreases to the right? use Y as x
axs[1].add_collection(PolyCollection(proj(d,1,2,0), facecolor='#4aa3df', edgecolor='#123', linewidth=0.05, alpha=0.9))
axs[1].add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#083b08', linewidth=0.05, alpha=0.75))
axs[1].set_xlim(215,160); axs[1].set_ylim(155,230); axs[1].set_aspect('equal'); axs[1].set_title('side'); axs[1].grid(True)
# ear
axs[2].add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#083b08', linewidth=0.12))
axs[2].set_xlim(190,164); axs[2].set_ylim(164,190); axs[2].set_aspect('equal'); axs[2].set_title('ear'); axs[2].grid(True)
fig.tight_layout(); fig.savefig('project files', dpi=140)
print('ok', len(B.build_08c().decompose()), round(B.build_08c().volume()/1000,3), len(B.build_08d().decompose()), round(B.build_08d().volume()/1000,3))
