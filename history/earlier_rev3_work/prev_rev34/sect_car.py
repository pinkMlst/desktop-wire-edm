import sys
sys.path.insert(0,"project files")
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MP
from shapely.geometry import Polygon
import scene_rev3 as sc
from r3_lib import to_tm
S=sc.build("plate")
xs=[float(a) for a in sys.argv[1:3]]
fig,axs=plt.subplots(1,2,figsize=(22,10))
cols=dict(p08="#2f9e44",p08c="#e8590c",p08d="#1971c2",p08e="#9c36b5",p10="#f08c00",nutX_flange="#868e96",nutX_body="#868e96",screwX="#495057",carX="#adb5bd",railX="#868e96",beam="#ced4da",pul_F2="#fa5252",pul_F3="#fa5252",bolt_F3="#555",nozzle_guide="#12b886",motor_take="#222",spool_take="#4dabf7",p09="#e599f7",bolt_F2="#555",so_F2="#555",nut_F3="#555",shaftX="#555",coupX="#777",brgX="#777")
for ax,x in zip(axs,xs):
    for n,c in cols.items():
        if n not in S: continue
        m=to_tm(S[n].man)
        sec=m.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
        if sec is None: continue
        for e in sec.discrete:
            e=np.asarray(e)
            ax.add_patch(MP(e[:,1:3],closed=True,fc=c,ec="k",alpha=.55,lw=.6))
        ax.text(*(np.asarray(sec.vertices)[:,1:3].mean(0)),n,fontsize=7)
    ax.set_xlim(120,360); ax.set_ylim(90,240); ax.set_aspect("equal"); ax.set_title("YZ section at X=%.1f"%x); ax.grid(alpha=.3)
    ax.axhline(180,color="r",lw=.5); 
plt.tight_layout(); plt.savefig("/tmp/sect_car.png",dpi=60)
