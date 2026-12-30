import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
S=sc.build("plate")
for n in ("res50w","res_screws","res_tnuts","col_L","bar_L","bar_Rr","tplr_bot_L","plate01_RL","p13","bolts_br_L"):
    print(n,[round(v,2) for v in S[n].man.bounding_box()])
for th in (RES_TH, -RES_TH, 0, 90):
    pass
print("RES_C",RES_C,"RES_TH",RES_TH)
