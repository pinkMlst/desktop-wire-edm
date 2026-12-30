import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh, itertools
from scipy.spatial import cKDTree
import build_rev3 as B, motor_mounts33 as MM
from r3_lib import *
def samp(m): return trimesh.sample.sample_surface(to_tm(m),8000)[0]
def dist(a,b): return max(cKDTree(b).query(a)[0].max(), cKDTree(a).query(b)[0].max())
rots={"id":[0,0,0],"x180":[180,0,0],"y180":[0,180,0],"z180":[0,0,180],"z90":[0,0,90],"z-90":[0,0,-90],"x90":[90,0,0],"x-90":[-90,0,0],"y90":[0,90,0],"y-90":[0,-90,0]}
for nm,fn in (("r3_05",B.build_05),("r3_05b",B.build_05b),("r3_06",B.build_06),("r3_07",B.build_07),("r3_04y",B.build_04y),("r3_03y",MM.build_03y)):
    m=fn(); o=samp(m)
    mir=m.mirror([1,0,0])
    best=(1e9,None)
    for k,r in rots.items():
        t=mir.rotate(r)
        d=dist(o,samp(t))
        if d<best[0]: best=(d,k)
    miry=m.mirror([0,1,0])
    besty=(1e9,None)
    for k,r in rots.items():
        d=dist(o,samp(miry.rotate(r)))
        if d<besty[0]: besty=(d,k)
    print(nm,"mirrorX best rot",best[1],round(best[0],2)," | mirrorY best rot",besty[1],round(besty[0],2))
