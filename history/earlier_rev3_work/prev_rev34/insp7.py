
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
for n in ("p11","p13"):
    tm = to_tm(S[n].man)
    y0 = S[n].bb[0][1]
    for yy in (y0+6.0, y0+12.0, y0+25.0):
        sec = tm.section(plane_origin=[0,yy,0], plane_normal=[0,1,0])
        if sec is None: print(n, yy, "none"); continue
        out = []
        for e in sec.discrete:
            e = np.asarray(e); out.append((round(e[:,0].min(),1), round(e[:,0].max(),1), round(e[:,2].min(),1), round(e[:,2].max(),1)))
        out.sort(key=lambda q: -(q[1]-q[0])*(q[3]-q[2]))
        print(n, "Y=%.1f" % yy, len(out), "loops (x0,x1,z0,z1):", out[:8])
