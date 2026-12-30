import sys, numpy as np, trimesh, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
R='project files'
sys.path.insert(0,R)
import scene_rev3 as S, build_rev3 as B
sc=S.build()
def tm(n): return B.to_tm(sc[n].man)
fig,axs=plt.subplots(1,3,figsize=(21,8))
def draw_section(ax, m, origin, normal, color, lw=1.2, ls='-'):
    sec=m.section(plane_origin=origin, plane_normal=normal)
    if sec is None: return
    for ent in sec.entities:
        pts=sec.vertices[ent.points]
        ax.plot(pts[:,0] if normal[2]==1 else pts[:,0], pts[:,1] if normal[2]==1 else pts[:,2], color=color, lw=lw, ls=ls)
ax=axs[0]
for n,c in (('p05','#e8590c'),('p05b','#1c7ed6'),('p06','#e8590c')):
    draw_section(ax, tm(n), [0,0,36.0], [0,0,1], c)
    draw_section(ax, tm(n), [0,0,40.5], [0,0,1], c, 1.0, '--')
for n,c in (('screwY','k'),('nutY_flange','#b8862f'),('carY','g')):
    pass
ax.set_aspect('equal'); ax.set_title('top sections z=36 solid, z=40.5 dashed'); ax.grid(True, alpha=.3)
ax.set_xlim(-15,315); ax.set_ylim(120,200)
ax=axs[1]
for n,c in (('p05','#e8590c'),('p05b','#1c7ed6')):
    draw_section(ax, tm(n), [0,0,36.0], [0,0,1], c)
    draw_section(ax, tm(n), [0,0,40.5], [0,0,1], c, 1.2, '--')
ax.set_aspect('equal'); ax.set_xlim(230,310); ax.set_ylim(130,190); ax.grid(True, alpha=.3); ax.set_title('right side Y carriage zoom')
ax=axs[2]
for n,c in (('p05','#e8590c'),('p05b','#1c7ed6')):
    draw_section(ax, tm(n), [290,0,0], [1,0,0], c)
draw_section(ax, tm('screwY'), [290,0,0],[1,0,0],'k')
ax.set_aspect('equal'); ax.set_xlim(125,190); ax.set_ylim(25,80); ax.grid(True, alpha=.3); ax.set_title('section at X 290 (Y horizontal, Z vertical)')
plt.savefig('top.png', dpi=80)
