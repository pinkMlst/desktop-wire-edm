import sys, numpy as np, trimesh
sys.path.insert(0, "project files")
import build_rev3 as B
for f in sys.argv[1:]:
    tm = trimesh.load(f)
    nz = tm.face_normals[:, 2]; zc = tm.triangles_center[:, 2]
    steep = (nz < -0.715) & (zc > 0.15)
    sub = tm.submesh([np.where(steep)[0]], append=True, only_watertight=False)
    print(f, "extents", np.round(tm.extents,2))
    for comp in sub.split(only_watertight=False):
        e = comp.bounds[1] - comp.bounds[0]
        print("  area", round(comp.area,1), "ext", np.round(e,2), "z0", round(comp.bounds[0][2],2), "bounds", np.round(comp.bounds,2).tolist(), "nz", round(float(comp.face_normals[:,2].mean()),3), "flag", comp.area > 4 and min(e[0], e[1]) > 8)
