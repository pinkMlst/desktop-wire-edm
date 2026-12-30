import sys; sys.path.insert(0,"project files")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
its=[(to_tm(it.man),it.color,0.6 if it.kind=="tank" else 1.0) for n,it in S.items() if not n.startswith("_")]
fig,axs=plt.subplots(1,3,figsize=(30,11))
views=[(-1.5708,0.0,"from -X side (looking +X)"),(3.14159,0.0,"from front (-Y)"),(-0.7,0.35,"iso")]
for ax,(yaw,p,t) in zip(axs,views):
    P=render(ax,its,yaw,p,(125,265,165),75,M=1100); ax.set_title(t)
    for (x,y,z,lab) in [(94,279,128,"p10min"),(138,291,188,"p10max"),(150,281,150,"ret"),(XC,YB,140,"beam")]:
        px,py=P((x,y,z)); ax.plot(px,py,"r.",ms=5); ax.text(px,py,lab,color="red",fontsize=10)
plt.tight_layout(); plt.savefig("_tk_cur.png",dpi=70)
