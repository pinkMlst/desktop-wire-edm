import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc, numpy as np
from r3_lib import *
S=sc.build("plate")
def gap(a,b,xw=XC,yt=YT_NOM):
    A=sc.shifted(S[a],xw,yt); B=sc.shifted(S[b],xw,yt)
    return round(float(A.min_gap(B,60.0)),2), round(float((A^B).volume()),3)
for i in range(3):
    print("nboltY%d"%i, {o:gap("nboltY%d"%i,o) for o in ("p05","p05b","carY","screwY")}, flush=True)
    print("nboltX%d"%i, {o:gap("nboltX%d"%i,o) for o in ("p08","p08e","p08f","carX","screwX","spool_supply")}, flush=True)
print("p05b vs p05",gap("p05b","p05"),"p08e vs p08f",gap("p08e","p08f"),"p08e vs spool",gap("p08e","spool_supply"), "p08e vs p08", gap("p08e","p08"))
print("p05b vs carY",gap("p05b","carY"),"p08e vs carX",gap("p08e","carX"))
YN=["nutY_flange","nutY_body","nutY_spring","nutY_preload"]; XN=["nutX_flange","nutX_body","nutX_spring","nutX_preload"]
print("Y flange vs carY",gap("nutY_flange","carY"),"X flange vs carX",gap("nutX_flange","carX"))
print("YT_MIN Y stack vs coupY", min(gap(n,"coupY",XC,YT_MIN)[0] for n in YN), "vs p03_Y", min(gap(n,"p03_Y",XC,YT_MIN)[0] for n in YN))
print("XW_MAX X stack vs p04_X", min(gap(n,"p04_X",XW_MAX,YT_NOM)[0] for n in XN))
for n in YN: print(n,"vs p05",gap(n,"p05"),"vs carY",gap(n,"carY"))
for n in XN: print(n,"vs p08",gap(n,"p08"),"vs p08f",gap(n,"p08f"),"vs spool",gap(n,"spool_supply"))
