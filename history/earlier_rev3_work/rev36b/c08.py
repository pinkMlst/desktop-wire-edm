import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from nose import *
from iso import *
import matplotlib; matplotlib.use("Agg")
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
exec(open('project files').read().split('d = build_08d()')[0])
from manifold3d import CrossSection
c0=build_08c()
def reg(m,z): return unary_union([Polygon(p) for p in m.slice(z).to_polygons()])
def nose(m, rx, ry, tip=164.0, z0=95.0, z1=101.5):
    yc = tip + ry
    cyl = Manifold.cylinder(z1-z0+2, 1.0, 1.0, 192).scale([rx, ry, 1.0]).translate([XC, yc, z0-1])
    back = box(100.0, 200.0, yc, 320.0, z0-1, z1+1)
    zone = box(100.0, 200.0, 150.0, 320.0, z0, z1)
    return (m ^ zone ^ (cyl + back)) + (m - zone)
# hex pocket and bore outlines
hexp = reg(c0, 100.0)
filled = unary_union([Polygon(g.exterior) for g in (hexp.geoms if hasattr(hexp,'geoms') else [hexp])])
hexvoid = filled.difference(hexp)
print('hex void bounds', np.round(hexvoid.bounds,2), 'area', round(hexvoid.area,2))
bore = reg(c0, 97.0); fb = unary_union([Polygon(g.exterior) for g in (bore.geoms if hasattr(bore,'geoms') else [bore])]); borevoid = fb.difference(bore)
print('bore void bounds', np.round(borevoid.bounds,2))
cands=[(10,6),(10,4),(12,6),(10,8),(14,7),(11,5)]
fig=plt.figure(figsize=(24,6*len(cands)))
crop=([0,0,1],[0,0,120])
for i,(rx,ry) in enumerate(cands):
    c=nose(c0,rx,ry)
    r1 = reg(c,100.0); f1 = unary_union([Polygon(g.exterior) for g in (r1.geoms if hasattr(r1,'geoms') else [r1])])
    wh = f1.exterior.distance(hexvoid)
    r2 = reg(c,97.0); f2 = unary_union([Polygon(g.exterior) for g in (r2.geoms if hasattr(r2,'geoms') else [r2])])
    wb = f2.exterior.distance(borevoid)
    # top flat: area of top face outside hex, compare
    print(f"rx{rx} ry{ry}: removed {c0.volume()-c.volume():.1f} added {(c-c0).volume():.3f} wall hex {wh:.2f} wall bore {wb:.2f} bodies {len(c.decompose())}")
    ax=fig.add_subplot(len(cands),4,4*i+1); draw(ax, c, 'top', f'rx{rx} ry{ry} top', xlim=(138,162), ylim=(162,192), grid=1)
    ax=fig.add_subplot(len(cands),4,4*i+2, projection='3d'); iso(ax, [(c,'#2a9d8f')], (150,178,140), 60, 15, -120, 'iso', crop=crop)
    ax=fig.add_subplot(len(cands),4,4*i+3, projection='3d'); iso(ax, [(c,'#2a9d8f')], (150,176,100), 26, -25, -110, 'boss from below', crop=([0,0,1],[0,0,120]))
    ax=fig.add_subplot(len(cands),4,4*i+4); draw(ax, c, 'front', 'front', xlim=(138,162), ylim=(94,104), grid=0.5)
plt.tight_layout(); plt.savefig('_rev36b/c08.png', dpi=65)
