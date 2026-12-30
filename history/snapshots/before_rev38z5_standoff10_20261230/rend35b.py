import sys; sys.path.insert(0,".")
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
def pick(names):
    return [(to_tm(S[n].man), S[n].color, 1.0) for n in names if n in S]
fig,axs=plt.subplots(1,3,figsize=(33,12))
top=["p08","p08c","p08d","p08f","p09","p10","motor_take","shaft_take","spool_take","wire_return","wire_sup_carr","wire_cut","spool_supply","pul_F3","nozzle_guide"]
render(axs[0],pick(top),np.pi/2,0.0,(135,235,170),95,M=1200); axs[0].set_title("Side: upright 5840-31ZY on r3_10, tapered r3_08d nose")
render(axs[1],pick(top),np.pi*0.8,0.25,(130,240,170),95,M=1200); axs[1].set_title("Three-quarter view")
low=["p09","p09d_A","p09d_B","brg_front","bolt_front","nut_front","wire_cut","wire_return","p09b"]
render(axs[2],pick(low),np.pi*0.25,0.35,(150,181,17),24,M=1200); axs[2].set_title("Lower ceramic 608-2RS with r3_09d wire-capture lips")
plt.tight_layout(); plt.savefig("rev35_preview.png",dpi=70)
