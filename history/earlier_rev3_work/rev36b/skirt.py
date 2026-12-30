import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from nose import *
from r3_lib import _ccw
from iso import *
import matplotlib; matplotlib.use("Agg")
from shapely.geometry import Polygon
from shapely.ops import unary_union
exec(open('project files').read().split('d = build_08d()')[0])
d0=build_08d(); c0=build_08c()
seat = unary_union([Polygon(p) for p in c0.slice(187.99).to_polygons()])
def reg(m,z): return unary_union([Polygon(p) for p in m.slice(z).to_polygons()])
c0area = seat.intersection(reg(d0,188.01)).area
def dome(m, zc, rz, ry, rx=12.0, tip=179.5):
    yc = tip + ry
    ell = ellipsoid((XC, yc, zc), (rx, ry, rz), 192)
    back = box(100.0, 200.0, yc, 320.0, 150.0, 260.0)
    return m ^ (ell + back)

def seat_skirt(d, h, ext):
    # restore original material within the r3_08c footprint up to height h above the bottom,
    # plus original material within a 45-degree (or steeper) cone expanding 'ext' around that footprint
    foot2d = seat.buffer(0)
    # prism of footprint
    from manifold3d import CrossSection
    polys = [np.array(g.exterior.coords)[:-1].tolist() for g in (foot2d.geoms if hasattr(foot2d,'geoms') else [foot2d])]
    fp = Manifold.extrude(CrossSection([_ccw(list(map(tuple,p))) for p in polys]), h).translate([0,0,188.0])
    lip = d0 ^ fp
    # cone: hull of lip and expanded footprint at z=188+h+ext
    exp = seat.buffer(ext, join_style=1, quad_segs=24)
    polys2 = [np.array(g.exterior.coords)[:-1].tolist() for g in (exp.geoms if hasattr(exp,'geoms') else [exp])]
    top = Manifold.extrude(CrossSection([_ccw(list(map(tuple,p))) for p in polys2]), 0.01).translate([0,0,188.0+h+ext])
    cone = Manifold.batch_hull([lip, top])
    return d + ((lip + cone) ^ d0)

d = dome(d0,188,18,11.38,12)
res={}
for h,ext in ((0.4,0.8),(0.6,1.5),(0.3,1.0)):
    s = seat_skirt(d,h,ext)
    ca = seat.intersection(reg(s,188.01)).area
    print(h,ext,"contact",round(ca,2),"/",round(c0area,2),"added",round((s-d0).volume(),3),"vol",round(s.volume(),1), "bodies", len(s.decompose()))
    res[(h,ext)] = s
crop=([0,1,0],[0,212,0])
fig=plt.figure(figsize=(24,12))
items=[('dome only',d)]+[(f'skirt h{h} ext{e}',s) for (h,e),s in res.items()]
for i,(lab,m) in enumerate(items):
    ax=fig.add_subplot(2,4,i+1); draw(ax, m, 'top', lab+' top', xlim=(134,166), ylim=(177,196), grid=1)
    ax=fig.add_subplot(2,4,4+i+1, projection='3d'); iso(ax, [(m,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 32, 18, -120, lab+' iso', crop=crop)
plt.tight_layout(); plt.savefig('_rev36b/skirt.png', dpi=75)
