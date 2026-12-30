import sys; sys.path.insert(0,".")
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
keep_pref=("p08","p09","p10","motor_take","shaft_take","spool_take","wire","beam","carX","railX","nozzle","pul_F3","spool_supply","tank")
its=[]
for n,it in S.items():
    if n.startswith("_") or not n.startswith(keep_pref): continue
    if n in ("tank_cradle",): continue
    its.append((to_tm(it.man),it.color,1.0))
# views: look along +X (side, Y horizontal), look along -Y (front, X horizontal)
fig,axs=plt.subplots(1,2,figsize=(26,13))
render(axs[0],its,np.pi/2,0.0,(140,230,150),110,M=1200); axs[0].set_title("side (looking +X)")
render(axs[1],its,0.0,0.0,(140,230,150),110,M=1200); axs[1].set_title("front (looking +Y)")
plt.tight_layout(); plt.savefig("rev35_before.png",dpi=70)
