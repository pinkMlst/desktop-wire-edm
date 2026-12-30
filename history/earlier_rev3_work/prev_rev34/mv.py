
import sys; sys.path.insert(0,"project files")
import numpy as np, scene_rev3 as sc
from r3_lib import *
S = sc.build("plate"); names=[n for n in S if not n.startswith("_")]
new=[n for n in names if n.startswith(("psu_","uno_","shield_","a4988","p15"))]
best={}
for xw,yt in [(XC,YT_NOM)]+[(x,y) for x in (XW_MIN,XW_MAX) for y in (YT_MIN,YT_MAX)]:
    for n in names:
        if S[n].grp=="" or n in new: continue
        for g,mem in (("PSU",[m for m in new if m.startswith("psu_")]),("Uno",[m for m in new if not m.startswith("psu_")])):
            for m in mem:
                v=S[m].man.min_gap(sc.shifted(S[n],xw,yt),200.0)
                if v<best.get(g,(999,))[0]: best[g]=(round(float(v),1),n,m,xw,yt)
print(best)
