import numpy as np, trimesh
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
pr = trimesh.load('_rev36e/proto_ell.stl')
fig = plt.figure(figsize=(18, 6), facecolor='white')
views = [(10, 90, 'from rear +Y'), (10, 60, 'rear right'), (10, 120, 'rear left')]
for i,(e,a,t) in enumerate(views):
    ax = fig.add_subplot(1,3,i+1, projection='3d')
    pc = Poly3DCollection(pr.triangles, facecolor='#c8a24a', edgecolor=(0,0,0,0.15), linewidth=0.1)
    ax.add_collection3d(pc)
    ax.set_xlim(120, 180); ax.set_ylim(270, 300); ax.set_zlim(185, 230)
    ax.set_box_aspect((60, 30, 45))
    ax.view_init(e, a); ax.set_title(t)
plt.tight_layout(); plt.savefig('_rev36e/proto_rear.png', dpi=80)
# check bodies and slot breakthrough: count
print(pr.is_watertight, len(pr.split(only_watertight=False)))
