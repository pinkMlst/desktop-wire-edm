import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from nose import *
from iso import *
exec(open('project files').read().split('d = build_08d()')[0])
import matplotlib; matplotlib.use("Agg")
from shapely.geometry import Polygon
from shapely.ops import unary_union
d0=build_08d(); c0=build_08c()
seat = unary_union([Polygon(p) for p in c0.slice(187.99).to_polygons()])
def reg(m,z): return unary_union([Polygon(p) for p in m.slice(z).to_polygons()])
c0area = seat.intersection(reg(d0,188.01)).area
def dome(m, zc, rz, ry, rx, tip):
    yc = tip + ry
    ell = ellipsoid((XC, yc, zc), (rx, ry, rz), 192)
    back = box(100.0, 200.0, yc, 320.0, 150.0, 260.0)
    return m ^ (ell + back)
cands=[(188,16,12.68,14.50,176.0),(188,18,18.01,16.89,176.0),(188,18,23.00,15.42,174.0),(186,16,10.85,11.62,174.0),(188,20,23.96,19.22,176.0),(186,18,15.82,13.34,174.0)]
fig = plt.figure(figsize=(24, 5.2*len(cands)))
crop=([0,1,0],[0,212,0])
for i,(zc,rz,ry,rx,tip) in enumerate(cands):
    d=dome(d0,zc,rz,ry,rx,tip)
    ca = seat.intersection(reg(d,188.01)).area
    print(f"zc{zc} rz{rz} ry{ry} rx{rx} tip{tip}: removed {d0.volume()-d.volume():.1f} contact {ca:.2f}/{c0area:.2f} added {(d-d0).volume():.3f} bodies {len(d.decompose())}")
    ax=fig.add_subplot(len(cands),4,4*i+1); draw(ax, d, 'top', f'top zc{zc} rz{rz} ry{ry} rx{rx} tip{tip}', xlim=(134,166), ylim=(177,208), grid=1)
    ax=fig.add_subplot(len(cands),4,4*i+2); draw(ax, d, 'side', 'side', xlim=(177,200), ylim=(186,208), grid=1)
    ax=fig.add_subplot(len(cands),4,4*i+3, projection='3d'); iso(ax, [(d,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 32, 25, -125, 'iso', crop=crop)
    ax=fig.add_subplot(len(cands),4,4*i+4, projection='3d'); iso(ax, [(d,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 32, 40, -80, 'iso top', crop=crop)
plt.tight_layout(); plt.savefig('_rev36b/try5.png', dpi=70)
