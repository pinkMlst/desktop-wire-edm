import sys, pickle, numpy as np, trimesh
sys.path.insert(0, "project files")
import build_rev3 as B
from r3_lib import *
M = pickle.load(open("project files","rb"))
def dmin(a, b):
    A = to_tm(a) if not isinstance(a, trimesh.Trimesh) else a
    Bm = to_tm(b) if not isinstance(b, trimesh.Trimesh) else b
    return min(trimesh.proximity.closest_point(A, Bm.vertices)[1].min(), trimesh.proximity.closest_point(Bm, A.vertices)[1].min())
for zz in (178.0, 179.0, 179.5, 180.0):
  for xx in (146.0, 154.5):
    nut = cyl_y(6.27, 300.0, 302.4, xx, zz)
    # socket wrench 5.5 mm nut: typical socket OD ~9.5
    sock = cyl_y(9.5, 300.0, 308.0, xx, zz)
    print("Z", zz, "X", xx, "nut-p08f", round(dmin(nut, M["p08f"]),2), "nut-p08", round(dmin(nut, B.build_08()),2), "socket9.5-p08f", round(dmin(sock, M["p08f"]),2), "socket-dowel", round(dmin(sock, M["dowel0"]),2))
# fan clearance of holes in p08
p08 = B.build_08()
fan = wire_fan(True)
print("fan vs p08 overlap", round((fan ^ p08).volume(),3))
