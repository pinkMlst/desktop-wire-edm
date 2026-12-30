
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm, YT_NOM
sc = S.build()
tm = to_tm(sc["p06"].man)
old_pre = trimesh.load("project files")
# old STL is print orientation; rebuild old from archive source instead
import importlib.util
spec = importlib.util.spec_from_file_location("bold", "project files")
# archive file has no .py extension; load via SourceFileLoader
from importlib.machinery import SourceFileLoader
bold = SourceFileLoader("bold", "project files").load_module()
mo = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
to = to_tm(mo)
print("old scene bounds", np.round(to.bounds,3).tolist(), "new", np.round(tm.bounds,3).tolist())
def runs(mesh, y, z, xs):
    c = mesh.contains(np.stack([xs, np.full_like(xs, y), np.full_like(xs, z)], 1))
    out=[]; inr=False
    for x,v in zip(xs,c):
        if v and not inr: st=x; inr=True
        if inr and not v: out.append((round(st,2), round(x-0.05,2))); inr=False
    if inr: out.append((round(st,2), round(xs[-1],2)))
    return out
xs = np.arange(-10, 70, 0.05)
# captive nut slots: slot at CY0 +-16, Z 44..46.8, opens inboard. scan Y at fixed X inside leg, Z 45.4
cy = S.B.CY0
for nm, mesh in (("old", to), ("new", tm)):
    ys = np.arange(cy-30, cy+30, 0.02)
    for x in (58.0, 55.0):
        c = mesh.contains(np.stack([np.full_like(ys, x), ys, np.full_like(ys, 45.4)],1))
        voids=[]; inr=False
        for y,v in zip(ys,c):
            if (not v) and not inr: st=y; inr=True
            if inr and v: voids.append((round(st,2), round(y-0.02,2), round(y-0.02-st,2))); inr=False
        print(nm, "slot voids along Y at X", x, "Z45.4:", voids)
    # leg seat Z 41 face: compare material footprint at z=41.05 and 41.6
    for z in (41.05, 41.3, 41.6, 42.4):
        print(nm, "leg z", z, runs(mesh, cy, z, xs)[-1:])
    # riser bottom
    for z in (43.05, 44.0, 45.0, 45.6):
        print(nm, "riser z", z, runs(mesh, cy, z, xs))
# M8 bore old dia
zs = np.arange(25, 37, 0.01)
for nm, mesh in (("old", to), ("new", tm)):
    c = mesh.contains(np.stack([np.full_like(zs, 24.0), np.full_like(zs, cy-20), zs],1))
    v = zs[~c]; print(nm, "bore dia", round(v.max()-v.min()+0.01, 2))
# mounting interface: intersection of leg with utable top region
ut = sc["utable"].man
print("p06 ^ utable vol", (sc["p06"].man ^ ut).volume())
# leg bottom contact area: vertices at z=41 within leg
for nm, mesh in (("old", to), ("new", tm)):
    v = mesh.vertices[np.abs(mesh.vertices[:,2]-41.0) < 1e-3]
    print(nm, "verts at Z41 X range", round(v[:,0].min(),2), round(v[:,0].max(),2), "Y", round(v[:,1].min(),2), round(v[:,1].max(),2))
