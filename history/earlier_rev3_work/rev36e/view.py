import sys; sys.path.insert(0,'project files')
from common import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
cur = trimesh.load('r3_08d_upper_arm_x1.stl')
pr = trimesh.load('_rev36e/proto_ell.stl')
fig = plt.figure(figsize=(18, 10), facecolor='white')
def draw(ax, meshes, colors, elev, azim, title):
    for mm, c in zip(meshes, colors):
        pc = Poly3DCollection(mm.triangles, alpha=1.0, facecolor=c, edgecolor=(0,0,0,0.08), linewidth=0.05)
        ax.add_collection3d(pc)
    allv = np.vstack([m.vertices for m in meshes])
    mn, mx = allv.min(0), allv.max(0); ctr = (mn+mx)/2; r = (mx-mn).max()/2
    ax.set_xlim(ctr[0]-r, ctr[0]+r); ax.set_ylim(ctr[1]-r, ctr[1]+r); ax.set_zlim(ctr[2]-r, ctr[2]+r)
    ax.view_init(elev, azim); ax.set_axis_off(); ax.set_title(title)
# engineering orientation for both
def to_eng_from_build(mm):
    return mm
axes = [fig.add_subplot(2,3,i+1, projection='3d') for i in range(6)]
draw(axes[0], [pr], ['#c8a24a'], 25, -60, 'proto iso')
draw(axes[1], [pr], ['#c8a24a'], 25, -120, 'proto iso 2')
draw(axes[2], [pr], ['#c8a24a'], 0, -90, 'proto side')
draw(axes[3], [pr], ['#c8a24a'], 90, -90, 'proto top')
draw(axes[4], [cur], ['#c8a24a'], 25, -60, 'current print iso')
draw(axes[5], [pr], ['#c8a24a'], 15, 90, 'proto rear')
plt.tight_layout(); plt.savefig('_rev36e/proto_view.png', dpi=70)
