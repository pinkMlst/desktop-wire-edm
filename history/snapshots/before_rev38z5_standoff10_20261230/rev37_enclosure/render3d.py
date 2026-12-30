import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import enclosure37_unified as E
from r3_lib import *
base=to_tm(E.build_base()); lid=to_tm(E.build_lid())
def draw(ax, tm, color, alpha=1.0):
    pc=Poly3DCollection(tm.triangles, facecolor=color, edgecolor=(0,0,0,0.08), linewidths=0.15, alpha=alpha)
    ax.add_collection3d(pc)
fig=plt.figure(figsize=(16,8), dpi=100)
for i,(elev,azim,title,lid_on) in enumerate([(25,-60,'Base from rear (+Y), lid off',False),(25,-60,'Base + lid',True),(60,-120,'Base from above, showing top notches',False)]):
    ax=fig.add_subplot(1,3,i+1,projection='3d')
    draw(ax, base, '#f4a261')
    if lid_on:
        l2=lid.copy(); l2.apply_translation([0,0,0]); draw(ax, l2, '#ffd8b8', 0.55)
    ax.set_xlim(50,250); ax.set_ylim(330,400); ax.set_zlim(55,155)
    ax.set_box_aspect((200,70,100))
    ax.view_init(elev=elev, azim=azim); ax.set_title(title)
    ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
fig.tight_layout(); fig.savefig(E.OUTD+'render3d.png')
print('ok')
