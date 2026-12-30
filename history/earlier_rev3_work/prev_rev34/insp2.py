
import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc, cables_rev3 as cb
from r3_lib import *
import numpy as np
S = sc.build("plate")
for n in ("p06","p05","p08b","p08c","p08","tank_rim","cscrew1","clamp1","ring_terminal","lead_black","p09"):
    if n in S: print(n, [round(float(v),1) for v in S[n].bb[0]], [round(float(v),1) for v in S[n].bb[1]])
c = [q for q in cb.cables() if q["n"]=="spark_red"][0]
for xw,yt in ((74,45),(150,98.75)):
    p,_ = cb.centerline(c,xw,yt); p=np.array(p); i=np.argmin(np.abs(p[:,0]-0)+0)
    print(xw,yt,"pts bbox",p.min(0).round(1),p.max(0).round(1))
    # lowest Z portion near p06
    print([ [round(v,1) for v in q] for q in p[::12]])
