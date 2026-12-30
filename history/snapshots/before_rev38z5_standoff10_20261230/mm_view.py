
import sys
sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from _iso import *
S=sc.build("plate")
def T(n): return to_tm(S[n].man)
fig,axs=plt.subplots(2,2,figsize=(18,14))
ctx_y=[("bar_L","#c9ced4",1),("bar_F","#c9ced4",1),("plate01_FL","#4c6ef5",1),("motY","#343a40",1),("railY","#adb5bd",1),("coupY","#f59f00",1),("screwY","#ced4da",1)]
for ax,(yaw,pit) in zip(axs.ravel(),((-0.9,0.5),(-2.2,0.5),(0.3,0.9),(-1.2,-0.4))):
    its=[(T(n),c,a) for n,c,a in ctx_y]+[(T("p03_Y"),"#e8590c",1)]
    render(ax,its,yaw,pit,focus=(10,10,30),rad=75)
plt.tight_layout(); plt.savefig("project files",dpi=60)
