import sys, pickle, numpy as np
sys.path.insert(0, "project files")
import scene_rev3 as sc
import build_rev3 as B
from r3_lib import *
M = pickle.load(open("project files","rb"))
S = sc.build("plate")
for n in ("p08","p08c","p08d","p10"):
    me = S[n].man.to_mesh()
    M[n] = __import__("trimesh").Trimesh(np.asarray(me.vert_properties)[:,:3], np.asarray(me.tri_verts), process=False)
    print(n, np.round(M[n].bounds,2).tolist())
for i, xx in enumerate(B.TK_MOUNT_X):
    for nm, mm in ((f"mnt_bolt{i}", cyl_y(3.0, 284.5, 304.5, xx, B.TK_MOUNT_Z) + cyl_y(5.5, 281.5, 284.5, xx, B.TK_MOUNT_Z)),
                   (f"mnt_nut{i}", cyl_y(6.27, 300.0, 302.4, xx, B.TK_MOUNT_Z, 6) - cyl_y(3.0, 299.0, 303.4, xx, B.TK_MOUNT_Z, 6))):
        me = mm.to_mesh(); M[nm] = __import__("trimesh").Trimesh(np.asarray(me.vert_properties)[:,:3], np.asarray(me.tri_verts), process=False)
pickle.dump(M, open("project files","wb"))
