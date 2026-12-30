import sys
sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
print("YW",YW,"YB",YB,"F2_Y",F2_Y,"F3_Y",F3_Y,"F3_Z",F3_Z,"Z_RUN",Z_RUN,"H_Y",H_Y0,H_Y1,"H_Z",H_Z0,H_Z1,"PL_Z",PL_Z0,PL_Z1,"XW",XW_MIN,XW_MAX,"XC",XC)
for n in ["p08","p08c","p08d","p08e","screwX","nutX_flange","nutX","brgX","railX","carX","p04_X","p03_X","motX","shaftX","coupX","beam","bar_Rr","p13","p11","p14","p12","p10","motor_take","spool_take","pul_F2","pul_F3","so_F2","bolt_F2","bolt_F3","nut_F3","bolt_F1","p17","p17b","wire_cut","nozzle_guide","p09","tnuts_03x","p03_X"]:
    if n in S: print(n, S[n].grp, np.round(S[n].bb,1).tolist())
print([n for n in S if "nut" in n.lower() or "screw" in n.lower()][:30])
