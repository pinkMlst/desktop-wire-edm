import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from nose import *
exec(open('project files').read().split('d = build_08d()')[0])
from shapely.geometry import Polygon
from shapely.ops import unary_union
d0=build_08d(); c0=build_08c()
sl_c = unary_union([Polygon(p) for p in c0.slice(187.99).to_polygons()])
def dome(m, zc, rz, ry, rx=12.0, ykeep=None):
    yc = 179.5 + ry
    ell = ellipsoid((XC, yc, zc), (rx, ry, rz))
    back = box(100.0, 200.0, yc if ykeep is None else ykeep, 320.0, 150.0, 260.0)
    return m ^ (ell + back)
cands = [(188,16,7.08,12),(188,18,11.38,12),(188,17,9.0,12),(188,16,7.08,13),(188,18,11.38,14)]
fig, axs = plt.subplots(len(cands),3, figsize=(18,5*len(cands)))
for i,(zc,rz,ry,rx) in enumerate(cands):
    d = dome(d0, zc, rz, ry, rx)
    sd = unary_union([Polygon(p) for p in d.slice(188.01).to_polygons()])
    print(zc,rz,ry,rx, "removed", round(d0.volume()-d.volume(),1), "contact", round(sl_c.intersection(sd).area,2), "bodies", len(d.decompose()))
    draw(axs[i,0], d, 'top', f'top zc{zc} rz{rz} ry{ry} rx{rx}', xlim=(134,166), ylim=(177,208), grid=1)
    draw(axs[i,1], d, 'side', 'side', xlim=(177,200), ylim=(186,208), grid=1)
    draw(axs[i,2], d, 'front', 'front', xlim=(134,166), ylim=(186,206), grid=1)
plt.tight_layout(); plt.savefig('_rev36b/try3.png', dpi=80)
