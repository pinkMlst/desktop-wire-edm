
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
old = trimesh.load("project files")
new = trimesh.load("project files")
for nm, t in (("old", old), ("new", new)):
    print(nm, "vol_cm3", round(t.volume/1000, 3), "wt", t.is_watertight, "wind", t.is_winding_consistent, "bodies", t.body_count, "ext", np.round(t.extents, 2).tolist())

sc = S.build()
p06 = sc["p06"].man
tm = to_tm(p06)
print("scene p06 bounds", np.round(tm.bounds, 3).tolist())
# cross-sections in the mirrored frame at mid Y between features: use Y = 158.75 (between the two axles, no holes)
def xr(mesh, y, z, xlo=-20, xhi=80):
    s = mesh.section(plane_origin=[0, y, z], plane_normal=[0, 0, 1])
    return s
# measure slot width: scan along X at given z by ray tests using contains
def span_x(mesh, y, z, xs):
    pts = np.stack([xs, np.full_like(xs, y), np.full_like(xs, z)], 1)
    return mesh.contains(pts)
xs = np.arange(-10, 70, 0.05)
for z in (22.0, 30.0, 42.0, 46.0, 50.0, 60.0, 80.0, 104.0, 105.0, 110.0):
    c = span_x(tm, 158.75, z, xs)
    runs = []
    inrun = False
    for x, v in zip(xs, c):
        if v and not inrun: start = x; inrun = True
        if inrun and not v: runs.append((round(start,2), round(x-0.05,2))); inrun = False
    if inrun: runs.append((round(start,2), round(xs[-1],2)))
    print("z", z, "material X runs", runs)
# cheek bottom
for z in (21.0, 21.4, 21.6, 22.0):
    c = span_x(tm, 158.75, z, xs)
    print("cheek z", z, "any material", bool(c.any()), "x", (round(xs[c].min(),2), round(xs[c].max(),2)) if c.any() else None)
# bore diameter: scan z around 31 at axle Y 138.75, through inner cheek x ~ 24
for d_ in ():
    pass
zs = np.arange(25, 37, 0.01)
pts = np.stack([np.full_like(zs, 24.0), np.full_like(zs, 138.75), zs], 1)
c = tm.contains(pts)
void = zs[~c]
print("bore vertical void at x24:", round(void.min(),2), round(void.max(),2), "dia", round(void.max()-void.min()+0.01, 2))
