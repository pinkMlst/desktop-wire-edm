import sys; sys.path.insert(0,"project files")
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
its=[]
for n,it in S.items():
    if n.startswith("_") or it.kind=="tank" and n!="tank_rim": continue
    its.append((to_tm(it.man),it.color,1.0))
fig,axs=plt.subplots(1,2,figsize=(28,14))
for ax,(yaw,t) in zip(axs,((0.0,"yaw 0"),(3.14159,"yaw 180"))):
    P=render(ax,its,yaw,1.57,(150,170,40),200,M=1200)
    ax.set_title(t)
    for x in range(0,301,50):
        for y in (0,340):
            px,py=P((x,y,0)); ax.plot(px,py,"r.",ms=4); ax.text(px,py,f"{x},{y}",fontsize=9,color="red")
    for y in range(0,341,50):
        px,py=P((0,y,0)); ax.text(px,py,f"y{y}",fontsize=9,color="blue")
plt.tight_layout(); plt.savefig("rev34_preview.png",dpi=70)
