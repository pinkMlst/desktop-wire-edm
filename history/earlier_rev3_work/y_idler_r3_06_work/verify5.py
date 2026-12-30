
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
sc = S.build()
tn = to_tm(sc["p06"].man)
stl = trimesh.load("project files")
print("stl wt", stl.is_watertight, "wind", stl.is_winding_consistent, "bodies", stl.body_count, "ext", np.round(stl.extents,2).tolist(), "vol_cm3", round(stl.volume/1000,3))
cy = S.B.CY0
def void_range(vals, inside):
    v = vals[~inside]; return (round(v.min(),3), round(v.max(),3), round(v.max()-v.min()+ (vals[1]-vals[0]),3))
for nm, y in (("front", cy-20), ("rear", cy+20)):
    zs = np.arange(20, 40, 0.005)
    c = tn.contains(np.stack([np.full_like(zs, 24.0), np.full_like(zs, y), zs],1))
    print(nm, "vertical void at X24 (zmin, zmax, height)", void_range(zs, c))
    ys = np.arange(y-8, y+8, 0.005)
    for z in (29.88, 29.38, 30.38):
        c = tn.contains(np.stack([np.full_like(ys, 24.0), ys, np.full_like(ys, z)],1))
        print("   ", nm, "width in Y at Z", z, void_range(ys, c))
    # outer cheek
    zs2 = np.arange(20, 40, 0.005)
    c = tn.contains(np.stack([np.full_like(zs2, -4.0), np.full_like(zs2, y), zs2],1))
    print("    outer cheek vertical void", void_range(zs2, c))
# cheek bottoms
for x in (-4.0, 24.0):
    zs = np.arange(15, 50, 0.005)
    c = tn.contains(np.stack([np.full_like(zs, x), np.full_like(zs, cy), zs],1))
    print("cheek x", x, "bottom", round(zs[c].min(),3))
