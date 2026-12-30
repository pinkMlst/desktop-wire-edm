import sys; sys.path.insert(0,"project files")
import numpy as np
from build_rev3 import *
from r3_lib import *
from shapely.geometry import Polygon
which=sys.argv[1]; axis=sys.argv[2]
m = build_08d() if which=="08d" else build_08c()
for v in map(float, sys.argv[3].split(",")):
    if axis=="z": cs = m.slice(v); lab="(x,y)"
    elif axis=="x":
        cs = m.rotate([0,-90,0]).slice(v)  # rotate about Y by -90: (x,y,z)->(-z,y,x); slice at x'=v means z=-v? check
        lab="rot"
    elif axis=="y":
        cs = m.rotate([90,0,0]).slice(v); lab="rot"
    polys = cs.to_polygons()
    print(axis, v)
    for p in polys:
        P = Polygon(p).simplify(0.03)
        print("   ", np.round(np.array(P.exterior.coords),2).tolist())
