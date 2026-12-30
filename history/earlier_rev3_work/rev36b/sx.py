import sys; sys.path.insert(0,"project files")
import numpy as np
from build_rev3 import *
from r3_lib import *
from shapely.geometry import Polygon
for nm,m in (("08c",build_08c()),("08d",build_08d())):
  for x in (150.0, 143.0):
    cs = m.rotate([0,-90,0]).slice(-x)   # (x,y,z)->(-z,y,x): x'=-z, y'=y, z'=x ; slice z' = x
    print(nm,"X",x)
    for p in cs.to_polygons():
        P=Polygon(p).simplify(0.03)
        a=np.array(P.exterior.coords)
        print("   (y,z)", np.round(np.c_[a[:,1], -a[:,0]],2).tolist())
