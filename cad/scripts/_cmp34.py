import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from scipy.spatial import cKDTree
import build_rev3 as B, motor_mounts33 as MM
from r3_lib import *
def samp(m): return trimesh.sample.sample_surface(to_tm(m),6000)[0]
def dist(a,b):
    return max(cKDTree(b).query(a)[0].max(), cKDTree(a).query(b)[0].max())
def moved(m, kind):
    if kind=="mirrorX": return m.mirror([1,0,0]).translate([300.0,0,0])
    if kind=="rotZ180": return m.rotate([0,0,180]).translate([300.0,340.0,0])
for nm,fn in (("r3_05",B.build_05),("r3_05b",B.build_05b),("r3_06",B.build_06),("r3_07",B.build_07),("r3_04y",B.build_04y),("r3_03y",MM.build_03y)):
    m=fn()
    A=samp(moved(m,"mirrorX")); C=samp(moved(m,"rotZ180"))
    best=(1e9,None)
    # try rotating the rotZ180 placement about principal axes through its own center, and translations
    for ax,ang in (("none",0),("x",180),("y",180),("z",180),("z",90),("z",-90)):
        t=moved(m,"rotZ180")
        if ax!="none":
            c=np.array(t.bounding_box()).reshape(2,3).mean(0)
            t=t.translate(list(-c)).rotate([180 if ax=="x" else 0, 180 if ax=="y" else 0, ang if ax=="z" else 0]).translate(list(c))
        d=dist(A,samp(t))
        if d<best[0]: best=(d,ax+str(ang))
    print(nm,"mirror vs rot180 placement, best extra rotation:",best[1],"hausdorff",round(best[0],2))
