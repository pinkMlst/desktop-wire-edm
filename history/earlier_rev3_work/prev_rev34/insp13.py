
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
for n in ("p11","p12","p13","p14"):
    print(n, [tuple(np.round(v,1)) for v in S[n].bb])
tm = to_tm(S["p11"].man)
sec = tm.section(plane_origin=[0,358.0,0], plane_normal=[0,1,0])
for e in sec.discrete:
    e=np.asarray(e)
    if e[:,0].min()>250: print("p11 Y358 loop X", e[:,0].min().round(1), e[:,0].max().round(1), "Z", e[:,2].min().round(1), e[:,2].max().round(1))
tm = to_tm(S["p13"].man)
sec = tm.section(plane_origin=[0,358.0,0], plane_normal=[0,1,0])
for e in sec.discrete:
    e=np.asarray(e)
    if e[:,2].min()>175: print("p13 Y358 loop X", e[:,0].min().round(1), e[:,0].max().round(1), "Z", e[:,2].min().round(1), e[:,2].max().round(1))
for n in ("p11","p13"):
    tm = to_tm(S[n].man)
    for yy in (355, 372):
        sec = tm.section(plane_origin=[0,yy,0], plane_normal=[0,1,0])
        e = np.vstack([np.asarray(q) for q in sec.discrete])
        print(n, "Y", yy, "overall X", e[:,0].min().round(1), e[:,0].max().round(1), "Z", e[:,2].min().round(1), e[:,2].max().round(1))
