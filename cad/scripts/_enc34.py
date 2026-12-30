import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
def inside(m, pts):
    # use manifold: points inside solid via ray? use trimesh contains
    tm=to_tm(m)
    return tm.contains(pts)
for box_, parts, rng in (
  ("uno", ["p15a","p15b"], ((-57,47),(351,433),(-5,41))),
  ("power", ["p11","p12"], ((154,259),(340,390),(62,148))),
  ("logic", ["p13","p14"], ((37,144),(340,376),(62,148))),
):
    (x0,x1),(y0,y1),(z0,z1)=rng
    step=1.0
    xs=np.arange(x0,x1,step)+0.5; ys=np.arange(y0,y1,step)+0.5; zs=np.arange(z0,z1,step)+0.5
    X,Y,Z=np.meshgrid(xs,ys,zs,indexing="ij")
    pts=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)
    occ=np.zeros(len(pts),bool)
    names=[n for n in S if not n.startswith("_")]
    for n in names:
        bb=S[n].man.bounding_box()
        if bb[0]>x1 or bb[3]<x0 or bb[1]>y1 or bb[4]<y0 or bb[2]>z1 or bb[5]<z0: continue
        occ |= inside(S[n].man, pts)
    free=(~occ).reshape(X.shape)
    print(box_, "free voxels", int(free.sum()), "cm3", round(free.sum()/1000,1))
    np.save(f"_free_{box_}.npy", free)
    np.save(f"_grid_{box_}.npy", np.array([xs[0],ys[0],zs[0],step]))
