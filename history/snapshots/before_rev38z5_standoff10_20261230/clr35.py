import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
S=sc.build("plate")
def gaps(a, names, lim):
    for n in names:
        if n not in S or n==a: continue
        v=(S[a].man ^ S[n].man).volume()
        if v>0.001: print("  overlap",a,n,round(v,2)); continue
        g=S[a].man.min_gap(S[n].man, lim)
        if g<lim: print("  gap",a,n,round(g,2))
alln=[n for n in S if not n.startswith("_")]
for a in ("motor_take","shaft_take","p10","p08d"):
    print("==",a,[round(float(v),1) for v in S[a].man.bounding_box()]); gaps(a, alln, 3.0)
# dowels
for i,(xx) in enumerate((XC-13.0, XC+13.0)):
    d = cyl_z(4.99, PL_Z1-5.0, PL_Z1+11.0, xx, B.DOWEL_Y)
    S["dowel%d"%i]=type("o",(object,),{"man":d})()
    print("== dowel",i)
    for n in ("cscrew_f0","cscrew_f1","ctie_f0","ctie_f1","carX","p08e","screwX"):
        v=(d ^ S[n].man).volume()
        print("  ",n,"overlap" if v>0.001 else "gap", round(v,2) if v>0.001 else round(d.min_gap(S[n].man, 20.0),2))
    # wall thickness: boss outer
# volumes
import trimesh
for f in ("r3_08d_upper_arm_x1.stl","r3_10_worm_takeup_bracket_x1.stl","r3_09d_ceramic_retainer_flange_x2.stl","r3_08_moving_c_frame_carriage_x1.stl","r3_08f_spool_cradle_x1.stl"):
    a=trimesh.load("_prev_rev34/"+f).volume; b=trimesh.load(f).volume
    print(f, round(a,1), round(b,1), "delta", round(b-a,1), "pct", round(100*(b-a)/a,1))
