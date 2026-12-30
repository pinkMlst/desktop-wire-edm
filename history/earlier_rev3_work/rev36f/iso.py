import sys, numpy as np, trimesh, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
R='project files'
sys.path.insert(0,R)
import scene_rev3 as S, build_rev3 as B
sc=S.build()
def tm(n): return B.to_tm(sc[n].man)
fig=plt.figure(figsize=(20,7))
views=[(25,-60),(25,120),(60,-90)]
for i,(el,az) in enumerate(views):
    ax=fig.add_subplot(1,3,i+1,projection='3d')
    for n,c,a in (('p05','#e8590c',0.55),('p05b','#1c7ed6',0.9),('nutY_flange','#d9a441',0.9),('screwY','#888888',0.5),('carY','#2f9e44',0.3)):
        m=tm(n)
        ax.add_collection3d(Poly3DCollection(m.triangles, facecolor=c, edgecolor='k', linewidths=0.05, alpha=a))
    ax.set_xlim(235,310); ax.set_ylim(125,190); ax.set_zlim(20,120)
    ax.set_box_aspect((75,65,100))
    ax.view_init(el,az); ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
plt.savefig('iso.png',dpi=80)
