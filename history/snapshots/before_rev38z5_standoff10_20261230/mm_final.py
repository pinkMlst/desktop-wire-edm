import sys
sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from _iso import *
S=sc.build("plate")
def T(n): return to_tm(S[n].man)
views_y=eval(sys.argv[1]); views_x=eval(sys.argv[2]); out=sys.argv[3]; dpi=int(sys.argv[4])
fig,axs=plt.subplots(1,2,figsize=(20,10))
ctx_y=[("bar_L","#ced4da",0.35),("bar_F","#ced4da",0.35),("plate01_FL","#4c6ef5",0.5),("motY","#343a40",0.15),("railY","#868e96",0.5),("coupY","#f59f00",1),("screwY","#adb5bd",1),("tnuts_03y","#fcc419",1),("bolts_03y","#0b7285",1)]
ctx_x=[("beam","#ced4da",0.35),("railX","#868e96",0.5),("motX","#343a40",0.15),("tnuts_03x","#fcc419",1),("bolts_03x","#0b7285",1)]
its=[(T(n),c,a) for n,c,a in ctx_y]+[(T("p03_Y"),"#e8590c",1)]
render(axs[0],its,views_y[0],views_y[1],focus=(10,15,30),rad=62)
its=[(T(n),c,a) for n,c,a in ctx_x if n in S]+[(T("p03_X"),"#e8590c",1)]
render(axs[1],its,views_x[0],views_x[1],focus=(10,335,150),rad=70)
axs[0].set_title("Y mount r3_03y: L-corner bracket, 4 x M3 (bar_L + bar_F)",fontsize=16,fontweight="bold")
axs[1].set_title("X mount r3_03x: L-saddle, 4 x M3 (beam rear + bottom)",fontsize=16,fontweight="bold")
plt.tight_layout(rect=(0,0,1,0.96)); plt.savefig(out,dpi=dpi)
