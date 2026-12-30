import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from _zrender import render
import scene_rev3 as sc
from r3_lib import to_tm
S=sc.build("plate")
def T(n): return to_tm(S[n].man)
ctx=[("beam","#ced4da"),("railX","#868e96"),("col_L","#ced4da"),("col_R","#ced4da"),("tplr_bot_L","#4c6ef5"),("tplr_bot_R","#4c6ef5"),("p03_X","#adb5bd"),("p04_X","#adb5bd"),("tnuts_br_L","#fcc419"),("tnuts_br_P","#fcc419"),("p17b","#9c36b5")]
its=[(T(n),c,1) for n,c in ctx]+[(T("p13"),"#e8590c",1),(T("p14"),"#f4a261",1),(T("p11"),"#d6336c",1),(T("p12"),"#f783ac",1),(T("bolts_br_L"),"#0b7285",1),(T("bolts_br_P"),"#0b7285",1)]
fig,axs=plt.subplots(1,2,figsize=(20,10),gridspec_kw=dict(width_ratios=[1.25,1]))
yaw,pit,yaw2,pit2=[float(v) for v in sys.argv[1:5]]
def lab(ax,P,pt,txt,pos,col="#0b7285"):
    x,y=P(pt); ax.annotate(txt,xy=(x,y),xycoords="data",xytext=pos,textcoords="axes fraction",fontsize=14,fontweight="bold",color=col,ha="center",va="center",arrowprops=dict(arrowstyle="->",color=col,lw=2),bbox=dict(fc="white",ec=col,alpha=.95,pad=3))
P=render(axs[0],its,yaw,pit,(150,350,105),150,M=1100)
axs[0].set_title("From behind (Power left, Logic right):\nthe lowered boxes ARE the upper rear T-brackets",fontsize=18,fontweight="bold")
lab(axs[0],P,(255,348,138),"Power wing\n2 M3 into beam",(0.17,0.90))
lab(axs[0],P,(43,348,138),"Logic wing\n2 M3 into beam",(0.83,0.90))
lab(axs[0],P,(228,348,74),"Power stem\n2 M3 into column R",(0.14,0.38))
lab(axs[0],P,(72,348,74),"Logic stem\n2 M3 into column L",(0.86,0.38))
lab(axs[0],P,(190,380,115),"r3_11 Power box",(0.30,0.12),"#d6336c")
lab(axs[0],P,(110,380,115),"r3_13 Logic box",(0.70,0.12),"#e8590c")
P2=render(axs[1],its,yaw2,pit2,(60,345,106),52,M=1100)
axs[1].set_title("Logic bracket close-up (heads face the rear,\nAllen key reaches all four)",fontsize=18,fontweight="bold")
lab(axs[1],P2,(43,348,138),"beam bolt\nX 43  Z 138",(0.27,0.90))
lab(axs[1],P2,(53.5,348,138),"beam bolt\nX 53.5  Z 138",(0.72,0.90))
lab(axs[1],P2,(72,348,80),"column bolt\nX 72  Z 80",(0.88,0.50))
lab(axs[1],P2,(72,348,68),"column bolt\nX 72  Z 68",(0.88,0.18))
plt.tight_layout(); plt.savefig(sys.argv[5],dpi=int(sys.argv[6]))
