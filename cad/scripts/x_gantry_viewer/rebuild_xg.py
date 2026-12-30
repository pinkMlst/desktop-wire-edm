import sys, pickle
sys.path.insert(0, "project files"); sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
old = pickle.load(open("project files", "rb"))
S = sc.build("plate")
M = dict(old)
def tm(m):
    me = m.to_mesh(); return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)
for n in ("p08", "p08c", "p08d", "p10"):
    M[n] = tm(S[n].man)
    print(n, np.round(M[n].bounds, 2).tolist(), "old", np.round(old[n].bounds, 2).tolist(), len(M[n].faces))
# unchanged printed parts must be identical to old
for n in ("p09", "p08e", "p08f", "p09b", "p09d_A", "p09d_B"):
    a = S[n].man; print(n, "scene bounds", np.round(to_tm(a).bounds, 2).tolist(), "pkl", np.round(old[n].bounds, 2).tolist())
print("old keys", sorted(old.keys()))
for i, xx in enumerate(B.TK_MOUNT_X):
    b = cyl_y(3.0, 284.5, 304.5, xx, B.TK_MOUNT_Z, 48) + cyl_y(5.7, 282.9, 284.5, xx, B.TK_MOUNT_Z, 48)
    M["mnt_bolt%d" % i] = tm(b)
    M["mnt_nut%d" % i] = tm(cyl_y(6.27, 300.0, 302.4, xx, B.TK_MOUNT_Z, 6))
    print("mnt", i, np.round(M["mnt_bolt%d" % i].bounds, 2).tolist(), np.round(M["mnt_nut%d" % i].bounds, 2).tolist())
pickle.dump(M, open("project files", "wb"))
