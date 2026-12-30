import sys, json
sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
rim=S["tank_rim"]
print("TY",TY,"LIP_X",LIP_X0,LIP_X1,"RIM_LIP_Y",RIM_LIP_Y,"TB",TB_X0,TB_X1,"Y_RET",Y_RET,"STEM",STEM_Y0,STEM_Y1)
rb=sc.shifted(rim,XC,YT_NOM)
print("rim bbox",np.round(rb.bounding_box(),2).tolist())
poses=[(XC,YT_NOM)]+[(x,y) for x in (XW_MIN,XW_MAX) for y in (YT_MIN,YT_MAX)]
res={}
for n,it in S.items():
    if n.startswith("_") or it.kind=="wire" or n in ("tank_rim",): continue
    for (xw,yt) in poses:
        sh=sc.shifted(it,xw,yt)
        b=np.array([sh.bounding_box()[:3],sh.bounding_box()[3:]]); rbb=np.array([rb.bounding_box()[:3],rb.bounding_box()[3:]])
        if np.all(b[0]-8<rbb[1]) and np.all(rbb[0]<b[1]+8):
            g=rb.min_gap(sh,8.0); ov=(rb^sh).volume() if g<0.01 else 0.0
            if n not in res or g<res[n][0]: res[n]=(round(float(g),3),round(xw,1),round(yt,1),round(float(ov),4))
for k,v in sorted(res.items(),key=lambda kv:kv[1][0])[:14]: print(k,v)
