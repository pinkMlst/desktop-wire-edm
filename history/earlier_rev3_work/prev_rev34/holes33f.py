import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc, numpy as np
from r3_lib import *
import build_rev3 as B
from shapely.geometry import Polygon
S=sc.build("plate"); cy=B.CY0
def centers(name, z, xmin):
    sec=to_tm(S[name].man).section([0,0,1],[0,0,z]); out=[]
    for e in sec.discrete:
        p=Polygon(np.asarray(e)[:,:2]); b=p.bounds
        if (b[2]-b[0])<6 and (b[3]-b[1])<6: out.append((round((b[0]+b[2])/2,2), round((b[1]+b[3])/2,2), round(b[2]-b[0],2)))
    return sorted(out)
print("p05b holes", centers("p05b",41,0), "expected Y", cy-10)
print("p05 holes", centers("p05",36,0))
print("p08e holes", centers("p08e",169,0), "expected X", XC+10)
print("p08 holes", centers("p08",164,0))
