import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for a,b in (("p10","motor_take"),("p10","wire_return"),("p10","shaft_take"),("p10","spool_take")):
    I=S[a].man ^ S[b].man
    print(a,b,round(I.volume(),2),[round(float(v),1) for v in I.bounding_box()] if I.volume()>0 else "")
for n in ("wire_return","spool_take"):
    print(n,[round(float(v),1) for v in S[n].man.bounding_box()])
