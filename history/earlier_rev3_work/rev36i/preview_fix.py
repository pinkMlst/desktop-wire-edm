
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B, r3_lib as L
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

c=L.to_tm(B.build_08c()); d=L.to_tm(B.build_08d())

def proj(mesh, ix, iy, order_axis):
    tri=mesh.triangles
    order=np.argsort(tri[:,:,order_axis].mean(axis=1))
    return [np.c_[t[:,ix], t[:,iy]] for t in tri[order]]

fig=plt.figure(figsize=(13.2, 11.2))
fig.suptitle('Rev 3.6i: r3_08d nose blend and r3_08c rounded nose, pulley arc, underside fillet', fontsize=13)
ax=fig.add_subplot(2,2,1)
ax.add_collection(PolyCollection(proj(d,0,1,2), facecolor='#4aa3df', edgecolor='none', alpha=0.95))
ax.add_collection(PolyCollection(proj(c,0,1,2), facecolor='#2ca02c', edgecolor='none', alpha=0.72))
ax.set_xlim(134,168); ax.set_ylim(160,214); ax.set_aspect('equal'); ax.grid(True, alpha=0.4)
ax.set_xlabel('X (mm)'); ax.set_ylabel('Y (mm)')
ax.set_title('A. Top View (+Z): no green corners past the blue rounded nose', fontsize=10)

ax=fig.add_subplot(2,2,2)
ax.add_collection(PolyCollection(proj(d,1,2,0), facecolor='#4aa3df', edgecolor='#1d4e73', linewidth=0.04, alpha=0.95))
ax.add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#145214', linewidth=0.04, alpha=0.78))
ax.set_xlim(230,160); ax.set_ylim(155,232); ax.set_aspect('equal'); ax.grid(True, alpha=0.4)
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)')
ax.set_title('B. Side View (-X): nose blend, pulley arc, underside fillet', fontsize=10)

ax=fig.add_subplot(2,2,3)
ax.add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#145214', linewidth=0.08))
ax.set_xlim(192,163); ax.set_ylim(156,190); ax.set_aspect('equal'); ax.grid(True, alpha=0.4)
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)')
ax.set_title('C. Close-up Side View (-X): r3_08c pulley ear', fontsize=10)

ax=fig.add_subplot(2,2,4, projection='3d')
for mesh, col in ((d,'#4aa3df'), (c,'#2ca02c')):
    pc=Poly3DCollection(mesh.triangles, facecolor=col, edgecolor='none', alpha=0.92)
    ax.add_collection3d(pc)
ax.set_xlim(120,180); ax.set_ylim(160,300); ax.set_zlim(90,235)
ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
ax.view_init(elev=18, azim=-60)
ax.set_title('D. 3/4 Iso: r3_08d + r3_08c', fontsize=10)
fig.tight_layout()
fig.savefig('project files', dpi=130)
print('preview saved')
