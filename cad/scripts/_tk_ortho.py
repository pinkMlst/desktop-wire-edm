import sys; sys.path.insert(0,"project files")
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
# orthographic projections via sampling points? use mesh projection: plot triangles projected
def proj(ax, axes, names_skip=()):
    for n,it in S.items():
        if n.startswith("_") or n in names_skip: continue
        tm=to_tm(it.man)
        v=tm.vertices
        tri=v[tm.faces]
        from matplotlib.collections import PolyCollection
        polys=[t[:,axes] for t in tri]
        ax.add_collection(PolyCollection(polys, facecolor=it.color, edgecolor="k", linewidths=0.05, alpha=0.5))
    ax.autoscale(); ax.set_aspect("equal"); ax.grid(True, alpha=.3)
fig,axs=plt.subplots(1,3,figsize=(30,12))
proj(axs[0],(1,2)); axs[0].set_title("look along X: horizontal Y, vertical Z"); axs[0].set_xlim(150,360); axs[0].set_ylim(0,240)
proj(axs[1],(0,2)); axs[1].set_title("look along Y: horizontal X, vertical Z"); axs[1].set_xlim(60,200); axs[1].set_ylim(80,240)
proj(axs[2],(0,1)); axs[2].set_title("look down Z: horizontal X, vertical Y"); axs[2].set_xlim(60,200); axs[2].set_ylim(150,360)
plt.tight_layout(); plt.savefig("_tk_ortho.png",dpi=70)
