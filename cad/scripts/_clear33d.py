import sys, json, math
sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
print("PSI deg",round(math.degrees(PSI),3),"S",round(SPOOL["xs"],2),round(SPOOL["y"],2),"F1tan",[round(v,2) for v in F1_TAN])
poses=[(XC,YT_NOM)]+[(x,y) for x in (XW_MIN,XW_MAX) for y in (YT_MIN,YT_MAX)]+[(float(x),YT_NOM) for x in np.linspace(XW_MIN,XW_MAX,7)]
targets=sys.argv[1:] or ["p17b","p17c","spool_supply","bolt_spool","bolthead_spool","nut_adjust","nut_lock","p17","wire_sup_static","p10"]
def bb(m): b=m.bounding_box(); return np.array([b[:3],b[3:]])
for t in targets:
    it=S[t]; res={}
    for n,o in S.items():
        if n==t or n.startswith("_") or frozenset((t,n)) in sc.MATED: continue
        for (xw,yt) in poses:
            a=sc.shifted(it,xw,yt); b=sc.shifted(o,xw,yt)
            A=bb(a);B=bb(b)
            if np.all(A[0]-6<B[1]) and np.all(B[0]<A[1]+6):
                g=a.min_gap(b,6.0); 
                if n not in res or g<res[n][0]: res[n]=(round(float(g),2),round(xw,1),round(yt,1))
    print(t,sorted(res.items(),key=lambda kv:kv[1][0])[:7])
