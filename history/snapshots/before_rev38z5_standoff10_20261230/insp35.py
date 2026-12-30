import sys; sys.path.insert(0,".")
import scene_rev3 as sc, takeup34 as T
from r3_lib import *
S=sc.build("plate")
for k in ["TK_Y","TK_Z","TK_R","XC","YW","Y_BRG_F","Z_BRG_F","Y_PUL_R","Z_PUL_R","ARM_Z0","ARM_Z1","H_Y0","H_Y1","STEM_Y0","STEM_Y1","Z_RUN","Y_RET","J_Z0"]:
    print(k, globals().get(k))
for n,it in S.items():
    if n.startswith("_"): continue
    b=it.man.bounding_box()
    if n in ("p08","p08c","p08d","p08f","p09","p09d","p09d0","p09d1","p10","motor_take","shaft_take","spool_take","p08e") or "09" in n or "brg" in n or "roll" in n or "cer" in n:
        print(n, [round(float(v),2) for v in b], getattr(it,"label","")[:70])
print(sorted(n for n in S if not n.startswith("_")))
