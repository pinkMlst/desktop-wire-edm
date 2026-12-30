
import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
def sec(n, z):
    tm = to_tm(S[n].man)
    s = tm.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
    if s is None: print(n, z, "none"); return
    for ent in s.discrete:
        e = np.asarray(ent)[:, :2]
        print(n, "z", z, "loop bbox x", e[:,0].min().round(1), e[:,0].max().round(1), "y", e[:,1].min().round(1), e[:,1].max().round(1))
for n in ("p04_X","p03_X"):
    for z in (140, 160, 178, 186):
        sec(n, z)
for n in ("p08","p08e","post_L","brgX","screwX","nutX_body"):
    print(n, S[n].bb.round(1).tolist())
