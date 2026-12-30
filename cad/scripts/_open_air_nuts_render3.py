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
fig,axs=plt.subplots(2,2,figsize=(22,19))
def lab(ax,P,pt,txt,pos,col="#0b7285"):
    x,y=P(pt); ax.annotate(txt,xy=(x,y),xycoords="data",xytext=pos,textcoords="axes fraction",fontsize=14,fontweight="bold",color=col,ha="center",va="center",arrowprops=dict(arrowstyle="->",color=col,lw=2),bbox=dict(fc="white",ec=col,alpha=0.9))
nutsY=[("nutY_flange",BR),("nutY_body","#c8963a"),("nutY_spring","#ced4da"),("nutY_preload","#b8862f")]+[(f"nboltY{i}","#343a40") for i in range(3)]
nutsX=[("nutX_flange",BR),("nutX_body","#c8963a"),("nutX_spring","#ced4da"),("nutX_preload","#b8862f")]+[(f"nboltX{i}","#343a40") for i in range(3)]
# Y front
its=[(T(n),c,1) for n,c in (("railY","#868e96"),("carY","#74c0fc"),("p05","#4dabf7"),("p05b","#ff922b"),("screwY","#495057"))+tuple(nutsY)]
P=render(axs[0,0],its,-2.25,0.42,(10,cy-14,46),46,M=1000)
axs[0,0].set_title("Y axis, from the front: brass flange flat on the outer face of r3_05b,\nbarrel + spring + preload nut stick out into open air",fontsize=17,fontweight="bold")
lab(axs[0,0],P,(10,cy-24,45),"brass anti-backlash nut\n(25 mm stack)",(0.20,0.86),"#a0701a")
lab(axs[0,0],P,(20,cy-19,55),"r3_05b solid wall\nZ 39 to 58",(0.82,0.84),"#e8590c")
lab(axs[0,0],P,(-2,cy-8,30),"MGN12H block\n(lip and flange 1.0 mm above)",(0.22,0.14))
# Y rear: clip nothing, look from behind (+Y) and above
its=[(T(n),c,1) for n,c in (("railY","#868e96"),("carY","#74c0fc"),("p05b","#ff922b"),("screwY","#495057"))+tuple(nutsY)]+[(clip(T("p05"),[1,0,0],[22.0,0,0]),"#4dabf7",1)]
P=render(axs[0,1],its,2.2,0.62,(10,cy-8,44),40,M=1000)
axs[0,1].set_title("Y axis, from behind: 3 M3 bolt heads (Top, Left, Right)\non the back of the solid wall, above the solid 3 mm foot",fontsize=17,fontweight="bold")
lab(axs[0,1],P,(2,cy-14,45),"Left bolt head\n(0.25 mm above foot)",(0.16,0.22),"#212529")
lab(axs[0,1],P,(18,cy-14,45),"Right bolt head",(0.86,0.30),"#212529")
lab(axs[0,1],P,(10,cy-14,53),"Top bolt head",(0.82,0.86),"#212529")
lab(axs[0,1],P,(10,cy-8,42),"solid foot Z 39 to 42\nwith screw groove",(0.50,0.95),"#e8590c")
lab(axs[0,1],P,(0,cy-10,42),"MGN12H bolt\nthrough solid foot",(0.12,0.55))
# X front
its2=[(T(n),c,1) for n,c in (("beam","#ced4da"),("railX","#868e96"),("carX","#74c0fc"),("p08","#4dabf7"),("p08d","#339af0"),("p08e","#ff922b"),("p08f","#f08c00"),("screwX","#495057"),("spool_supply","#ffa94d"))+tuple(nutsX)]
P2=render(axs[1,0],its2,0.75,0.40,(176,330,178),52,M=1000)
axs[1,0].set_title("X axis, from the +X side: brass nut hangs in open air off r3_08e,\nr3_08f right cheek has an arch portal over the tower",fontsize=17,fontweight="bold")
lab(axs[1,0],P2,(186,330,173),"brass anti-backlash nut\n(stack ends X = XC+47)",(0.84,0.28),"#a0701a")
lab(axs[1,0],P2,(170,318,183),"r3_08e solid wall\nZ 167 to 186",(0.22,0.86),"#e8590c")
lab(axs[1,0],P2,(173,330,196),"r3_08f arch portal",(0.80,0.88),"#d9480f")
# X rear: look from -X side, hide cradle left? clip cradle? show from behind the tower: camera from -X, but parts block. Use clip of p08f? show p08e from behind by clipping p08 at x<... instead remove p08f and p08d from view and look from behind-left
its3=[(T(n),c,1) for n,c in (("railX","#868e96"),("carX","#74c0fc"),("p08e","#ff922b"),("screwX","#495057"))+tuple(nutsX)]
its3.append((clip(T("p08"),[0,1,0],[0,345,0]),"#4dabf7",1))
P3=render(axs[1,1],its3,-2.3,0.62,(162,330,172),36,M=1000)
axs[1,1].set_title("X axis, from behind the tower (-X side, cradle hidden):\n3 M3 bolt heads (Top, Left, Right) above the solid 3 mm foot",fontsize=17,fontweight="bold")
lab(axs[1,1],P3,(164,322,173),"Left bolt head\n(0.25 mm above foot)",(0.16,0.22),"#212529")
lab(axs[1,1],P3,(164,338,173),"Right bolt head",(0.86,0.30),"#212529")
lab(axs[1,1],P3,(164,330,181),"Top bolt head",(0.80,0.86),"#212529")
lab(axs[1,1],P3,(160,330,170),"solid foot Z 167 to 170\nwith screw groove",(0.50,0.96),"#e8590c")
plt.tight_layout(); plt.savefig("project files",dpi=100)
print("ok")
