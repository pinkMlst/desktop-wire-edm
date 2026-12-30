import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
S=sc.build("plate")
for n in ("tpl_bot_L","tplr_bot_L","col_L","bar_L"):
    print(n,[round(v,2) for v in S[n].man.bounding_box()])
body,lugs=E.res_local()
for cx in (41.0, 39.0, 37.0):
    R=S["res50w"].man.translate([cx-RES_C[0],0,0])
    for b in ("col_L","tpl_bot_L","bar_L","tplr_bot_L","p13","bolts_br_L","tnuts_br_L"):
        o=R^S[b].man
        g=R.min_gap(S[b].man,20)
        print(cx,b,"overlap",round(o.volume(),1),[round(v,1) for v in o.bounding_box()] if o.volume()>0 else "","gap",round(g,2))
