
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
for n in ("p11","p12","p13","p14","gus_L","gus_R","motX","motY","coupX"):
    print(n, S[n].bb.round(1).tolist(), round(S[n].man.volume()/1000,1), "cm3")
import trimesh
for n in ("p11","p13"):
    tm = to_tm(S[n].man)
    for ax,name in ((2,"Z"),):
        pass
    # sections at 3 Z levels and 1 X level
    for z in (S[n].bb[0][2]+3, (S[n].bb[0][2]+S[n].bb[1][2])/2, S[n].bb[1][2]-3):
        sec = tm.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
        if sec is None: print(n,"z",round(z,1),"none"); continue
        for e in sec.discrete:
            e = np.asarray(e); print(n,"z",round(z,1),"loop x",e[:,0].min().round(1),e[:,0].max().round(1),"y",e[:,1].min().round(1),e[:,1].max().round(1))
