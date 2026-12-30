import sys; sys.path.insert(0,"project files")
import numpy as np, scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
for tag,rs in (("48mm",(12.0,17.5,23.0)),("60mm",(12.0,17.5,23.0,28.0))):
    out={}
    for r in rs:
        for u in (-16.0,0.0,16.0):
            w=sc.poly3(sc.wire_polys(XC,r,u)[2])
            for n in ("screwX","nutX_flange","p08e","brgX","p08f","spool_supply","motor_take","p09"):
                g=float(w.min_gap(S[n].man,40.0)); out[n]=min(out.get(n,99),round(g,2))
    print(tag,out)
# flange to hardware clearance (static geometry)
sp=S["spool_supply"].man
for n in ("p08e","screwX","nutX_flange","p08","p08c","p08d","p08f"):
    print("spool(48) vs",n, round(float(sp.min_gap(S[n].man,40.0)),2))
from manifold3d import Manifold
big=cyl_x(SP_FL_D_BIG,XC-16,XC-14,SPOOL_YC,SPOOL_ZC,64)+cyl_x(SP_FL_D_BIG,XC+14,XC+16,SPOOL_YC,SPOOL_ZC,64)
for n in ("p08e","screwX","nutX_flange","p08","p08c","p08d","p08f","nut_adjust","bolt_spool"):
    print("spool(60) vs",n, round(float(big.min_gap(S[n].man,40.0)),2), "overlap", round(float((big^S[n].man).volume()),4))
