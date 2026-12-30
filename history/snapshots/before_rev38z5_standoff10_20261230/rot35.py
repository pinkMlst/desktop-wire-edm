import sys; sys.path.insert(0,".")
import numpy as np, manifold3d as m3d
import scene_rev3 as sc, takeup34 as T
from r3_lib import *
S=sc.build("plate")
P=T.motor_parts()
mot=P["gear"]+P["motor"]+P["shaft_p"]+P["shaft_m"]
# rotate about X axis through (TK_Y, TK_Z): -90 deg about X maps -Y direction to +Z
def rot(m, ang):
    return m.translate([0,-TK_Y,-TK_Z]).rotate([ang,0,0]).translate([0,TK_Y,TK_Z])
for ang in (-90, 90):
    R=rot(mot,ang)
    print("ang",ang,"bbox",[round(float(v),1) for v in R.bounding_box()])
    for n,it in S.items():
        if n.startswith("_") or n in ("motor_take","shaft_take","spool_take","p10"): continue
        v=(R ^ it.man).volume()
        if v>0.01: print("   overlap",n,round(v,1))
        else:
            d=R.min_gap(it.man, 3.0) if hasattr(R,"min_gap") else None
            if d is not None and d<3.0: print("   gap",n,round(d,2))
