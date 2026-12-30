import sys; sys.path.insert(0,"project files")
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
cols={"bar":"#aab4be","plate":"#1f77b4","print":"#e8590c","rail":"#495057","carr":"#2f9e44","motor":"#212529","tank":"#9fd3f5"}
its=[]
for n,it in S.items():
    if n.startswith("_"): continue
    c=it.color
    its.append((to_tm(it.man),c,0.55 if it.kind=="tank" else 1.0))
fig,axs=plt.subplots(1,3,figsize=(30,12))
render(axs[0],its,0.0,1.55,(150,170,40),230,M=1200); axs[0].set_title("top, front (bar_F) at bottom")
render(axs[1],its,-0.6,0.6,(150,170,60),230,M=1200); axs[1].set_title("iso from front-left")
render(axs[2],its,2.5,0.6,(150,170,60),230,M=1200); axs[2].set_title("iso from rear-right")
plt.tight_layout(); plt.savefig(sys.argv[1],dpi=70)
