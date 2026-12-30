import sys, numpy as np, trimesh, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R='project files'
sys.path.insert(0,R)
import scene_rev3 as S, build_rev3 as B
sc=S.build()
def tm(n): return B.to_tm(sc[n].man)
fig,axs=plt.subplots(1,2,figsize=(18,9))
ax=axs[0]
for n,c in (('p05','#e8590c'),('p05b','#1c7ed6'),('carY','#2f9e44')):
    m=tm(n)
    # project edges: draw all triangle edges projected on XY
    tri=m.triangles
    for t in tri:
        ax.plot([t[0,0],t[1,0],t[2,0],t[0,0]],[t[0,1],t[1,1],t[2,1],t[0,1]],color=c,lw=0.3,alpha=0.6)
ax.set_aspect('equal'); ax.set_xlim(232,308); ax.set_ylim(130,188); ax.grid(True,alpha=.3); ax.set_title('top projection XY: r3_05 orange, r3_05b blue, MGN block green')
ax=axs[1]
for n,c in (('p05','#e8590c'),('p05b','#1c7ed6'),('screwY','k'),('nutY_flange','#b8862f')):
    m=tm(n)
    for t in m.triangles:
        ax.plot([t[0,1],t[1,1],t[2,1],t[0,1]],[t[0,2],t[1,2],t[2,2],t[0,2]],color=c,lw=0.3,alpha=0.6)
ax.set_aspect('equal'); ax.set_xlim(128,190); ax.set_ylim(28,70); ax.grid(True,alpha=.3); ax.set_title('side projection YZ')
plt.savefig('proj.png',dpi=90)
