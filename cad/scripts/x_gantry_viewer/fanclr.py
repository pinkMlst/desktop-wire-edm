import sys, pickle, numpy as np, trimesh
sys.path.insert(0, "project files")
import build_rev3 as B
from r3_lib import *
M = pickle.load(open("project files","rb"))
def dmin(a, b):
    A = to_tm(a) if not isinstance(a, trimesh.Trimesh) else a
    Bm = to_tm(b) if not isinstance(b, trimesh.Trimesh) else b
    return min(trimesh.proximity.closest_point(A, Bm.vertices)[1].min(), trimesh.proximity.closest_point(Bm, A.vertices)[1].min())
fan = wire_fan(True)
p08 = B.build_08(); p10 = B.build_10()
print("fan to p10", round(dmin(fan, p10),2), "fan to p08", round(dmin(fan, p08),2))
for xx in B.TK_MOUNT_X:
    hole = cyl_y(3.4, 280, 305, xx, B.TK_MOUNT_Z)
    print("hole", xx, "to fan", round(dmin(hole, fan),2))
# compare motor contact with old
import trimesh as T
old10 = None
