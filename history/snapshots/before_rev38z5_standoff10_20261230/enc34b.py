import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, rev33_parts as R33
from r3_lib import *
S=sc.build("plate")
UE=R33.UE
print("UE", UE.ac, UE.bc, UE.ia, UE.ib, UE.u0, UE.H, UE.rim, "W", R33.W_)
# cavity box
cav = box(UE.ac-UE.ia, UE.ac+UE.ia, UE.bc-UE.ib, UE.bc+UE.ib, UE.u0+R33.FL_, UE.rim)
print("cavity",[round(float(v),2) for v in cav.bounding_box()], "vol cm3", round(cav.volume()/1000,1))
occ=None
for n,it in S.items():
    if n.startswith("_") or n in ("p15a","p15b"): continue
    o=cav^it.man
    if o.volume()>0.5:
        print("inside",n,round(o.volume()/1000,2),[round(float(v),1) for v in o.bounding_box()])
        occ = o if occ is None else occ+o
free = cav - occ
print("free cm3", round(free.volume()/1000,1))
# free by z slices: area
for z in np.arange(UE.u0+R33.FL_+0.5, UE.rim, 2.0):
    s = free ^ box(-100,100,300,500,z,z+0.2)
    print("z",round(z,1),"free area mm2", round(s.volume()/0.2,0))
