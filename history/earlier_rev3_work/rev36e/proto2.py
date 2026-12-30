import sys; sys.path.insert(0, 'project files')
import numpy as np
import build_rev3 as B
from r3_lib import *
from r3_lib import _ccw
from manifold3d import OpType

K = 17.15/12.0

def sm(t):
    t = np.clip(t, 0.0, 1.0)
    return t*t*t*(t*(t*6-15)+10)

def half_w(y):
    if y <= 205.0: return 12.0
    if y <= 213.0: return 12.0 + (y-205.0)
    if y <= 284.0: return 20.0
    return 24.0

def params(y):
    a = half_w(y)
    # full nose-family ellipse
    h_ell = 188.0
    c_ell = 188.0 + K*a
    # slot-covering arch near nose: side height 197.4, crown 205.15
    h_nose = 197.4
    c_nose = 205.15
    # rear flange: side height 223.0, crown 224.6
    h_rear = 223.0
    c_rear = 224.8

    # blend from ellipse at 189 to nose arch by 191.0
    if y <= 189.0:
        h, c = h_ell, 205.15
    elif y < 189.15:
        t = sm((y-189.0)/0.15)
        h = h_ell + (h_nose-h_ell)*t
        c = 205.15
    elif y < 206.5:
        h, c = h_nose, c_nose
    elif y < 216.0:
        t = sm((y-206.5)/9.5)
        # target full ellipse at local width
        h = h_nose + (h_ell-h_nose)*t
        c = c_nose + (c_ell-c_nose)*t
    elif y < 262.0:
        h, c = h_ell, c_ell
    elif y < 285.5:
        t = sm((y-262.0)/23.5)
        h = h_ell + (h_rear-h_ell)*t
        c = c_ell + (c_rear-c_ell)*t
    else:
        h, c = h_rear, c_rear
    return a, h, c

def section(y, n=140):
    a, h, c = params(y)
    th = np.linspace(0, np.pi, n)
    xs = a*np.cos(th)
    zs = h + (c-h)*np.sin(th)
    th = np.linspace(np.pi, 0, n)
    xs = a*np.cos(th)
    zs = h + (c-h)*np.sin(th)
    pts = [(XC-a, 170.0), (XC-a, h)]
    for x, z in zip(xs, zs):
        pts.append((XC+x, float(z)))
    pts += [(XC+a, h), (XC+a, 170.0)]
    out=[]
    for p in pts:
        if not out or abs(p[0]-out[-1][0])>1e-7 or abs(p[1]-out[-1][1])>1e-7:
            out.append(p)
    return out

def slab(poly, y):
    cs = CrossSection([_ccw(poly)])
    return Manifold.extrude(cs, 0.02).rotate([-90,0,0]).scale([1,1,-1]).translate([0,y,0])

def keep(step=0.3):
    ys = [189.0, 189.03, 189.06, 189.10, 189.15] + list(np.arange(189.3, 292.0, step)); ys.append(292.0)
    slabs = [slab(section(float(y)), float(y)) for y in ys]
    parts = [Manifold.batch_hull([p,q]) for p,q in zip(slabs[:-1], slabs[1:])]
    return Manifold.batch_boolean(parts, OpType.Add)

m = B.build_08d()
k = keep()
zone = box(100, 200, 189.0, 293, 150, 260)
d = (m ^ zone ^ k) + (m - zone)
print('vol', round(m.volume(),1), '->', round(d.volume(),1), 'delta', round(d.volume()-m.volume(),1))
tm = B.to_tm(d)
print('wt', tm.is_watertight, 'wind', tm.is_winding_consistent, 'bodies', len(tm.split(only_watertight=False)), 'bounds', tm.bounds.round(2).tolist())
tm.export('_rev36e/proto2.stl')
for y in np.arange(189, 292.1, 4):
    a,h,c = params(float(y))
    print(f'Y {y:.1f} a {a:.2f} h {h:.2f} c {c:.2f}')
