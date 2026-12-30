
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
new06 = sc["p06"].man
tn = to_tm(new06); to = to_tm(old06)
stl = trimesh.load("project files")
print("stl wt", stl.is_watertight, "wind", stl.is_winding_consistent, "bodies", stl.body_count, "ext", np.round(stl.extents,2).tolist(), "vol", round(stl.volume/1000,3))
print("old vol", round(to.volume/1000,3), "new bounds", np.round(tn.bounds,3).tolist())
cy = S.B.CY0
def runs_z(mesh, x, y, zs):
    c = mesh.contains(np.stack([np.full_like(zs,x), np.full_like(zs,y), zs],1)); return zs[c]
zs = np.arange(15, 40, 0.01)
for x in (-4.0, 24.0):
    v = runs_z(tn, x, cy-20, zs)
    # bore void between material
    zz = np.arange(v.min(), v.max(), 0.01)
    c = tn.contains(np.stack([np.full_like(zz,x), np.full_like(zz, cy-20), zz],1))
    void = zz[~c]
    print("cheek x", x, "bottom", round(v.min(),2), "bore void", round(void.min(),3), round(void.max(),3), "dia", round(void.max()-void.min()+0.01,2), "centre", round((void.min()+void.max())/2,3), "meat below bore", round(void.min()-v.min(),3))
# cheek gap
xs = np.arange(-10, 30, 0.05)
c = tn.contains(np.stack([xs, np.full_like(xs, cy), np.full_like(xs, 23.0)],1))
xr = xs[c]; print("cheeks at z23 X:", round(xr.min(),2), "..", round(xr.max(),2))
# slot width at z 80
xs2 = np.arange(15, 65, 0.05)
c = tn.contains(np.stack([xs2, np.full_like(xs2, cy), np.full_like(xs2, 80.0)],1))
idx = np.where(np.diff(c.astype(int)) != 0)[0]
print("z80 transitions X", np.round(xs2[idx],2).tolist())
# leg seat identical
from r3_lib import box
d = (old06 ^ box(56.2, 63.2, 100, 220, 41.0, 58.0)) - new06
d2 = (new06 ^ box(56.2, 63.2, 100, 220, 41.0, 58.0)) - old06
print("leg X56.2..63.2 Z41..58 diff old-new", round(d.volume(),4), "new-old", round(d2.volume(),4))
for n in ("rollR0","rspcI0","rspcO0","rboltR0","rboltHR0","rnutR0"):
    bb = to_tm(sc[n].man).bounds
    print(n, np.round(bb,3).tolist(), "overlap p06", round((sc[n].man ^ new06).volume(),4), "overlap bar_L", round((sc[n].man ^ sc["bar_L"].man).volume(),3))
