import sys; sys.path.insert(0,"project files")
import numpy as np, itertools, scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
names=[n for n in S if not n.startswith("_")]
YN=["nutY_flange","nutY_body","nutY_spring","nutY_preload"]
XN=["nutX_flange","nutX_body","nutX_spring","nutX_preload"]
def gap(a,b,xw,yt,search=60.0):
    A=sc.shifted(S[a],xw,yt); B=sc.shifted(S[b],xw,yt)
    return float(A.min_gap(B,search)), float((A^B).volume())
poses=[(x,y) for x in np.linspace(XW_MIN,XW_MAX,11) for y in np.linspace(YT_MIN,YT_MAX,11)]+[(XW_MIN,YT_MIN),(XW_MAX,YT_MIN),(XW_MIN,YT_MAX),(XW_MAX,YT_MAX)]
res={}
for grp,nuts in (("Y",YN),("X",XN)):
    for nn in nuts:
        for o in names:
            if o==nn or o in YN+XN: continue
            best=(1e9,None,0)
            for xw,yt in poses:
                A=sc.shifted(S[nn],xw,yt).bounding_box(); Bb=sc.shifted(S[o],xw,yt).bounding_box()
                if not (np.all(np.array(A[:3])-25<np.array(Bb[3:])) and np.all(np.array(Bb[:3])<np.array(A[3:])+25)): continue
                g,v=gap(nn,o,xw,yt)
                if g<best[0]: best=(g,(round(xw,1),round(yt,1)),v)
            if best[0]<25: res[(nn,o)]=(round(best[0],2),best[1],round(best[2],4))
for k,v in sorted(res.items(),key=lambda kv: kv[1][0]): print(k,v)
print("--- specific")
for yt in (YT_MIN,YT_NOM):
    print("YT",yt,"Y stack vs coupY", min(gap(n,"coupY",XC,yt)[0] for n in YN), "vs p03_Y", min(gap(n,"p03_Y",XC,yt)[0] for n in YN))
for xw in (XW_MAX,XC):
    print("XW",xw,"X stack vs p04_X", min(gap(n,"p04_X",xw,YT_NOM)[0] for n in XN))
print("Y flange vs carY", gap("nutY_flange","carY",XC,YT_NOM)[0], "X flange vs carX", gap("nutX_flange","carX",XC,YT_NOM)[0])
for o in ("p08f","spool_supply","p08","bolt_spool","nut_adjust","carX","screwX"):
    print("p08e vs",o, round(gap("p08e",o,XC,YT_NOM)[0],2))
for o in ("p08f","spool_supply","p08","p05","p05b"):
    print("nut/other", o)
for n in XN: print(n,"vs p08f",round(gap(n,"p08f",XC,YT_NOM)[0],2),"vs spool",round(gap(n,"spool_supply",XC,YT_NOM)[0],2), "vs p08", round(gap(n,"p08",XC,YT_NOM)[0],2))
for n in YN: print(n,"vs p05",round(gap(n,"p05",XC,YT_NOM)[0],2),"vs carY",round(gap(n,"carY",XC,YT_NOM)[0],2))
print("p05b vs p05", gap("p05b","p05",XC,YT_NOM), "p08e vs p08", gap("p08e","p08",XC,YT_NOM), "p08e vs p08f", gap("p08e","p08f",XC,YT_NOM))
