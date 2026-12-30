import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
def near(a,b,d=0.0):
    A=np.array(a); B=np.array(b)
    return np.all(A[:3]<=B[3:]+d) and np.all(B[:3]<=A[3:]+d)
reg=[60,140,60,180,320,260]
for n,it in S.items():
    if n.startswith("_"): continue
    b=[float(v) for v in it.man.bounding_box()]
    if near(b,reg): print(n, [round(v,1) for v in b])
