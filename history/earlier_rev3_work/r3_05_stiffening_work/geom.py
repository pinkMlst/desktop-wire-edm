import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
from r3_lib import to_tm
import scene_rev3 as S
sc = S.build("plate")
m = to_tm(sc["p05"].man)
cy = 158.75
def span_x(z, y=cy):
    xs = np.arange(225, 250, 0.01)
    c = m.contains(np.stack([xs, np.full_like(xs, y), np.full_like(xs, z)], 1))
    # drop leg region x 230..247
    sel = (xs > 230) & (xs < 247)
    xx = xs[sel][c[sel]]
    return (round(xx.min(),2), round(xx.max(),2), round(xx.max()-xx.min()+0.01,2)) if len(xx) else None
for z in (45, 55.9, 57.5, 59.0, 70, 100, 110):
    print("drop leg X span at Z", z, span_x(z))
# Y extent
ys = np.arange(130, 190, 0.01)
c = m.contains(np.stack([np.full_like(ys, 235.0), ys, np.full_like(ys, 80.0)],1))
print("thickening Y span at X235 Z80", round(ys[c].min(),2), round(ys[c].max(),2))
c = m.contains(np.stack([np.full_like(ys, 240.0), ys, np.full_like(ys, 80.0)],1))
print("drop leg Y span at X240 Z80", round(ys[c].min(),2), round(ys[c].max(),2))
# haunches: inside corners
for x in (267.0, 268.5, 238.0, 236.0):
    zs = np.arange(100, 107, 0.01)
    c = m.contains(np.stack([np.full_like(zs, x), np.full_like(zs, cy), zs],1))
    print("x", x, "solid Z", (round(zs[c].min(),2), round(zs[c].max(),2)) if c.any() else None)
# nut slots width
for dy in (-16, 16):
    yy = np.arange(cy+dy-5, cy+dy+5, 0.005)
    c = m.contains(np.stack([np.full_like(yy, 240.0), yy, np.full_like(yy, 45.4)],1))
    v = yy[~c]; 
    # slot is void inside leg
    print("slot dy", dy, "void count", (~c).sum())
stl = trimesh.load("project files")
print("stl", stl.is_watertight, stl.is_winding_consistent, stl.body_count, np.round(stl.bounds,3).tolist(), round(stl.volume/1000,3))
