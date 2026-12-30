import sys; sys.path.insert(0, 'project files')
import numpy as np, trimesh
import build_rev3 as B
from r3_lib import *
from r3_lib import _ccw
from manifold3d import OpType

K = 17.15 / 12.0
def sm(t):
    t = np.clip(t, 0, 1); return t*t*(3-2*t)

def half_w(y):
    if y <= 205.0: return 12.0
    if y <= 213.0: return 12.0 + (y - 205.0)
    if y <= 284.0: return 20.0
    return 24.0

def ell_section(y, npts=160):
    a = half_w(y); b = K * a
    th = np.linspace(0, np.pi, npts)
    xs = a*np.cos(th); zs = 188.0 + b*np.sin(th)
    pts = [(XC + x, z) for x, z in zip(xs, zs)]
    pts.append((XC + a, 170.0)); pts.append((XC - a, 170.0))
    return pts

def slab(poly, y):
    cs = CrossSection([_ccw(poly)])
    return Manifold.extrude(cs, 0.02).rotate([-90, 0, 0]).scale([1, 1, -1]).translate([0, y, 0])

def keep_ell(y0=189.0, y1=292.0, step=0.25):
    ys = list(np.arange(y0, y1, step)); ys.append(y1)
    slabs = [slab(ell_section(float(y)), float(y)) for y in ys]
    parts = [Manifold.batch_hull([p, q]) for p, q in zip(slabs[:-1], slabs[1:])]
    return Manifold.batch_boolean(parts, OpType.Add)

m = B.build_08d()
keep = keep_ell()
zone = box(100, 200, 189.0, 293, 150, 260)
d = (m ^ zone ^ keep) + (m - zone)
print('vol before', m.volume(), 'after', d.volume(), 'status', d.status())
tm = B.to_tm(d)
print('wt', tm.is_watertight, 'bodies', len(tm.split(only_watertight=False)), 'bounds', tm.bounds.round(2).tolist())
tm.export('_rev36e/proto_ell.stl')
