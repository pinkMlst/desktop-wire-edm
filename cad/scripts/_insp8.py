
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
for n, cx in (("p13", 105.0), ("p11", 204.6)):
    tm = to_tm(S[n].man)
    prev = None
    for yy in np.arange(350.5, S[n].bb[1][1], 0.5):
        sec = tm.section(plane_origin=[0,yy,0], plane_normal=[0,1,0])
        sig = []
        if sec is not None:
            for e in sec.discrete:
                e = np.asarray(e); bb = (round(e[:,0].min(),1), round(e[:,0].max(),1), round(e[:,2].min(),1), round(e[:,2].max(),1))
                if (bb[1]-bb[0]) < 20 and (bb[3]-bb[2]) < 20 and abs((bb[0]+bb[1])/2 - cx) < 40 and abs((bb[2]+bb[3])/2 - 138) < 30: sig.append(bb)
        sig = sorted(sig)
        if sig != prev: print(n, "Y=%.1f" % yy, len(sig), sig[:6]); prev = sig
