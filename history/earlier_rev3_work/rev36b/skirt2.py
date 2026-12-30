import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/skirt.py').read().split('d = dome')[0])
import build_rev3 as B
from manifold3d import CrossSection
def prism(poly, z0, h):
    gs = poly.geoms if hasattr(poly,'geoms') else [poly]
    polys=[_ccw([tuple(p) for p in np.array(g.exterior.coords)[:-1]]) for g in gs if g.area>1e-6]
    return Manifold.extrude(CrossSection(polys), h).translate([0,0,z0])
def skirt(d, h, slope_deg=45.0, n=24):
    # layers: bottom lip h, then slices whose allowed region = seat offset by (z-h)*cot(slope), intersected with original
    out = d
    lip = prism(seat, 188.0, h) ^ d0
    out = out + lip
    ztop = 188.0 + h + 6.0
    zs = np.linspace(188.0+h, ztop, n)
    k = 1.0/np.tan(np.radians(slope_deg))
    for z0, z1 in zip(zs[:-1], zs[1:]):
        off = (z1 - 188.0 - h) * k   # use top of slice -> steeper or equal slope
        reg_ = seat.buffer(off, join_style=1, quad_segs=32)
        slab = prism(reg_, z0, z1-z0) ^ d0
        out = out + slab
    return out
d = dome(d0,188,18,11.38,12)
res=[]
for h,sd in ((0.5,45),(0.5,60),(0.3,45)):
    s = skirt(d,h,sd)
    ca = seat.intersection(reg(s,188.01)).area
    tm,_ = B._orient(to_tm(s), 'yrear')
    print(h, sd, 'contact', round(ca,2), 'added', round((s-d0).volume(),3), 'vol', round(s.volume(),1), 'bodies', len(s.decompose()), 'wt', tm.is_watertight, 'ovh', B.check_overhangs(tm))
    res.append((f'skirt h{h} {sd}deg', s))
crop=([0,1,0],[0,212,0])
fig=plt.figure(figsize=(25,11))
items=[('dome only',d)]+res
for i,(lab,m) in enumerate(items):
    ax=fig.add_subplot(2,4,i+1); draw(ax, m, 'top', lab+' top', xlim=(134,166), ylim=(177,196), grid=1)
    ax=fig.add_subplot(2,4,4+i+1, projection='3d'); iso(ax, [(m,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 32, 14, -118, lab+' iso', crop=crop)
plt.tight_layout(); plt.savefig('_rev36b/skirt2.png', dpi=75)
