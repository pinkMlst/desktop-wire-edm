
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B, r3_lib as L
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
cman=B.build_08c(); dman=B.build_08d()
print('08c bodies', len(cman.decompose()), 'vol', round(cman.volume()/1000,3), 'status', cman.status(), 'bounds', cman.bounding_box())
print('08d bodies', len(dman.decompose()), 'vol', round(dman.volume()/1000,3), 'status', dman.status(), 'bounds', dman.bounding_box())
c=L.to_tm(cman); d=L.to_tm(dman)
def proj(mesh, ix, iy, order_axis):
    tri=mesh.triangles
    order=np.argsort(tri[:,:,order_axis].mean(axis=1))
    return [np.c_[t[:,ix], t[:,iy]] for t in tri[order]]
fig,axs=plt.subplots(1,3,figsize=(16,6))
axs[0].add_collection(PolyCollection(proj(d,0,1,2), facecolor='#4aa3df', edgecolor='none', alpha=0.95))
axs[0].add_collection(PolyCollection(proj(c,0,1,2), facecolor='#2ca02c', edgecolor='none', alpha=0.72))
axs[0].set_xlim(134,166); axs[0].set_ylim(160,212); axs[0].set_aspect('equal'); axs[0].set_title('top'); axs[0].grid(True)
axs[1].add_collection(PolyCollection(proj(d,1,2,0), facecolor='#4aa3df', edgecolor='#123', linewidth=0.04, alpha=0.95))
axs[1].add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#083b08', linewidth=0.04, alpha=0.75))
axs[1].set_xlim(220,160); axs[1].set_ylim(155,230); axs[1].set_aspect('equal'); axs[1].set_title('side'); axs[1].grid(True)
axs[2].add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#083b08', linewidth=0.1))
axs[2].set_xlim(190,164); axs[2].set_ylim(162,190); axs[2].set_aspect('equal'); axs[2].set_title('ear'); axs[2].grid(True)
fig.tight_layout(); fig.savefig('project files', dpi=140)
print('saved')
