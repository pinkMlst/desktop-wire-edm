import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
def T(n): return to_tm(S[n].man)
def clip(tm, x):   # keep X <= x (capped) so the spool shows through the near post
    return trimesh.intersections.slice_mesh_plane(tm, [1,0,0], [x,0,0], cap=True)
base=[("beam","#ced4da"),("railX","#868e96"),("carX","#74c0fc"),("p08","#4dabf7"),("p08c","#4dabf7"),("p08d","#339af0"),("p08e","#a5d8ff"),("screwX","#495057"),("nutX_flange","#e9ecef"),("pul_F3","#e9ecef"),("bolt_F3","#868e96"),("p10","#ffd43b"),("p09","#ced4da"),("motor_take","#adb5bd"),("motX","#adb5bd")]
spoolset=[("p08f","#ff922b"),("spool_supply","#ffa94d"),("bolt_spool","#495057"),("nut_adjust","#495057"),("felt_spool","#868e96"),("washer_spool","#adb5bd")]
def wires(r,u,c): return (T("wire_cut") if False else to_tm(sc.poly3(sc.wire_polys(XC,r,u)[2])), c, 1)
fig,axs=plt.subplots(1,2,figsize=(22,10.5),gridspec_kw=dict(width_ratios=[1.1,1]))
its=[(T(n),c,1) for n,c in base+spoolset]+[wires(17.5,0.0,"#e03131")]
P=render(axs[0],its,0.95,0.55,(150,250,185),95,M=1000)
axs[0].set_title("Spool on the X carriage, directly above the MGN12H\n(r3_08f cradle, 48 mm spool, M8 axle)",fontsize=18,fontweight="bold")
def lab(ax,P,pt,txt,pos,col="#0b7285"):
    x,y=P(pt); ax.annotate(txt,xy=(x,y),xycoords="data",xytext=pos,textcoords="axes fraction",fontsize=14,fontweight="bold",color=col,ha="center",va="center",arrowprops=dict(arrowstyle="->",color=col,lw=2),bbox=dict(fc="white",ec=col,alpha=0.9))
lab(axs[0],P,(150,336,222),"48 mm spool\naxle Y 336, Z 218",(0.80,0.90),"#e8590c")
lab(axs[0],P,(172,320,170),"r3_08f cradle\n(posts + feet)",(0.88,0.50),"#e8590c")
lab(axs[0],P,(150,326,150),"MGN12H block\nand rail",(0.88,0.12))
lab(axs[0],P,(150,230,184),"wire runs under the arm\nin the flared channel",(0.30,0.90),"#e03131")
lab(axs[0],P,(150,175,180),"F3 pulley",(0.12,0.40))
# side view with the X<=XC half only, extreme wires
its2=[(clip(T(n),XC+0.2),c,1) for n,c in base+spoolset]
for r,u,c in ((12.0,0.0,"#e03131"),(17.5,0.0,"#f59f00"),(23.0,0.0,"#2f9e44"),(28.0,0.0,"#7048e8")): its2.append(wires(r,u,c))
P2=render(axs[1],its2,0.0,0.06,(150,255,185),105,M=1000)
axs[1].set_title("Side section at the spool centre (looking along -X):\nwire from empty (red) to full 48 mm (green) and 60 mm (violet)",fontsize=18,fontweight="bold")
lab(axs[1],P2,(150,338,200),"spool",(0.88,0.88),"#e8590c")
lab(axs[1],P2,(150,175,180),"F3\n3.5 to 9.1 deg\nentry angle",(0.12,0.62))
lab(axs[1],P2,(150,326,173),"X lead screw\n(arch tunnel in cradle)",(0.86,0.22))
plt.tight_layout(); plt.savefig("project files",dpi=110)
print("ok")
