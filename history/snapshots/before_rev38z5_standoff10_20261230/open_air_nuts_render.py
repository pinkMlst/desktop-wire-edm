import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
import build_rev3 as B
from r3_lib import *
S=sc.build("plate"); cy=B.CY0
def T(n): return to_tm(S[n].man)
def clip(tm, n, o): return trimesh.intersections.slice_mesh_plane(tm, n, o, cap=True)
BR="#d9a441"
fig,axs=plt.subplots(1,2,figsize=(22,10.5))
def lab(ax,P,pt,txt,pos,col="#0b7285"):
    x,y=P(pt); ax.annotate(txt,xy=(x,y),xycoords="data",xytext=pos,textcoords="axes fraction",fontsize=14,fontweight="bold",color=col,ha="center",va="center",arrowprops=dict(arrowstyle="->",color=col,lw=2),bbox=dict(fc="white",ec=col,alpha=0.9))
# Y: view from front-left, clip nothing
its=[(T("bar_L") if "bar_L" in S else T("railY"),"#ced4da",1)]
its=[(T(n),c,1) for n,c in (("railY","#868e96"),("carY","#74c0fc"),("p05","#4dabf7"),("p05b","#ff922b"),("screwY","#495057"),("coupY","#adb5bd"),("nutY_flange",BR),("nutY_body","#c8963a"),("nutY_spring","#ced4da"),("nutY_preload","#b8862f"))]
P=render(axs[0],its,-2.25,0.42,(10,cy-14,48),46,M=1000)
axs[0].set_title("Y axis: r3_05b moved forward, brass nut hangs in open air\nin front of the tower (no flange pocket in r3_05)",fontsize=18,fontweight="bold")
lab(axs[0],P,(10,cy-24,45),"brass anti-backlash nut\nflange + barrel + spring + preload",(0.22,0.86),"#a0701a")
lab(axs[0],P,(20,cy-19,50),"r3_05b tower\nwall Y cy-22..cy-16",(0.80,0.84),"#e8590c")
lab(axs[0],P,(10,cy-22,36),"r3_05 front trimmed\nto Y = cy-22",(0.80,0.22))
lab(axs[0],P,(-2,cy-5,30),"MGN12H block\n(flange 1.0 mm above)",(0.20,0.16))
# X: clip the right cradle cheek? show from +X rear
its2=[(T(n),c,1) for n,c in (("beam","#ced4da"),("railX","#868e96"),("carX","#74c0fc"),("p08","#4dabf7"),("p08d","#339af0"),("p08e","#ff922b"),("p08f","#f08c00"),("screwX","#495057"),("spool_supply","#ffa94d"),("nutX_flange",BR),("nutX_body","#c8963a"),("nutX_spring","#ced4da"),("nutX_preload","#b8862f"))]
P2=render(axs[1],its2,0.75,0.40,(172,330,180),52,M=1000)
axs[1].set_title("X axis: r3_08e flipped, brass nut hangs in open air\noff the +X face; r3_08f right cheek has an arch portal",fontsize=18,fontweight="bold")
lab(axs[1],P2,(186,330,173),"brass anti-backlash nut\n(stack ends X = XC+47)",(0.82,0.30),"#a0701a")
lab(axs[1],P2,(169,318,182),"r3_08e tower\nX 166..172",(0.30,0.88),"#e8590c")
lab(axs[1],P2,(173,330,196),"r3_08f arch portal\nover the tower",(0.80,0.86),"#d9480f")
lab(axs[1],P2,(150,336,222),"spool",(0.55,0.95))
plt.tight_layout(); plt.savefig("project files",dpi=110)
print("ok")
