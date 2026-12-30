import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for n in ("p08d","p08c","nozzle_guide","nozzle_power","pul_F3","wire_sup_carr","wire_cut","p08","p10","motor_take"):
    print(n,[round(float(v),2) for v in S[n].man.bounding_box()])
a=to_tm(S["p08d"].man)
for yy in (130,135,140,150,160,165,170,180,190,200,205,210,212):
    s=a.section([0,1,0],[0,yy,0])
    if s is None: print(yy,None); continue
    pts=np.vstack([np.array(e) for e in s.discrete])
    print("y",yy,"x",round(pts[:,0].min(),1),round(pts[:,0].max(),1),"z",round(pts[:,2].min(),1),round(pts[:,2].max(),1), "loops",len(s.discrete))
c=to_tm(S["p08c"].man)
for yy in (164,170,176,181,185,190,200,204):
    s=c.section([0,1,0],[0,yy,0])
    if s is None: print("c",yy,None); continue
    pts=np.vstack([np.array(e) for e in s.discrete])
    print("c y",yy,"x",round(pts[:,0].min(),1),round(pts[:,0].max(),1),"z",round(pts[:,2].min(),1),round(pts[:,2].max(),1))
