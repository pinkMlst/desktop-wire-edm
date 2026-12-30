
import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc
from r3_lib import *
import scene_rev2 as sr
S = sc.build("plate")
print("BENCH", sr.BENCH, "ZB0 ZB1", ZB0, ZB1, "SHAFT_Z", SHAFT_Z, "YB", YB, "XC", XC)
for n,it in S.items():
    if n.startswith("_"): continue
    if it.ui in ("Electronics Boxes",) or n in ("motY","motX","post_L","post_R","beam","railX","tank","tank_rim","tank_cradle","bar_Rr","bar_L","bar_R","bar_F","p03_X","p03_Y","coupX","p04_X","p08","p09") or n.startswith("p0") and False:
        print(n, it.ui, [round(float(v),1) for v in it.bb[0]], [round(float(v),1) for v in it.bb[1]])
import numpy as np
bb=np.array([it.bb for n,it in S.items() if not n.startswith("_")]); print(bb[:,0].min(0), bb[:,1].max(0))
for n,it in S.items():
    if n.startswith("_"): continue
    if it.bb[1][1] > 330 or it.bb[0][1] < 5: print("far", n, [round(float(v)) for v in it.bb[0]], [round(float(v)) for v in it.bb[1]])
