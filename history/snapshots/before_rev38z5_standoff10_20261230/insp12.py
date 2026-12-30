
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
def corners(e, ix, iy):
    pts=[]
    for i,p in enumerate(e):
        a=e[i-1]; b=e[(i+1)%len(e)]
        if np.linalg.norm(np.cross(p-a,b-p))>1e-3: pts.append((round(float(p[ix]),1), round(float(p[iy]),1)))
    return pts
tm = to_tm(S["p11"].man)
for z in (114.5, 125.5, 150.5):
    sec = tm.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
    for e in sec.discrete:
        e=np.asarray(e)
        c = [p for p in corners(e,0,1) if p[0] > 236]
        if c: print("Z",z,"nloop",len(e),"pts X>236:", c[:30])
tm = to_tm(S["p13"].man)
for x in (86.0, 80.0):
    sec = tm.section(plane_origin=[x,0,0], plane_normal=[1,0,0])
    for e in sec.discrete:
        e=np.asarray(e)
        c = [p for p in corners(e,1,2) if p[1] > 160]
        if c: print("X",x,"pts Z>160:", c[:30])
