import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from nose import *
exec(open('project files').read().split('d = build_08d()')[0])
from shapely.geometry import Polygon
from shapely.ops import unary_union
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
d0=build_08d(); c0=build_08c()
sl_c = unary_union([Polygon(p) for p in c0.slice(187.99).to_polygons()])
def dome(m, zc, rz, ry, rx=12.0):
    yc = 179.5 + ry
    ell = ellipsoid((XC, yc, zc), (rx, ry, rz))
    back = box(100.0, 200.0, yc, 320.0, 150.0, 260.0)
    return m ^ (ell + back)
def keep_seat(d, h, ch):
    # restore original bottom lip h thick over the r3_08c footprint (X 140..160), then 45deg ramp up to the dome
    foot = box(140.0, 160.0, 160.0, 215.0, 187.0, 188.0 + h)
    lip = d0 ^ foot
    # 45 deg ramp: wedge from z=188+h outward? ramp solid: below plane z - 188 - h <= (distance outside lip footprint)? build by hull of lip and lip raised
    ramp_top = (d0 ^ box(140.0-ch, 160.0+ch, 160.0, 215.0, 187.0, 188.0 + h + ch))
    ramp = Manifold.batch_hull([lip, (d0 ^ box(140.0-ch,160.0+ch,160.0,215.0,187.0,188.0+h+ch)).translate([0,0,ch])])
    return d, lip, ramp
d = dome(d0,188,18,11.38,12)
_, lip, ramp = keep_seat(d, 0.6, 1.2)
print("ramp bbox", np.round(ramp.bounding_box(),2))
d2 = d + (ramp ^ d0)
sd = unary_union([Polygon(p) for p in d2.slice(188.01).to_polygons()])
print("contact after", round(sl_c.intersection(sd).area,2), "orig", round(sl_c.intersection(unary_union([Polygon(p) for p in d0.slice(188.01).to_polygons()])).area,2))
print("added", round((d2-d0).volume(),3), "vol", round(d2.volume(),1))
fig = plt.figure(figsize=(20,7))
for k,(el,az) in enumerate([(20,-120),(15,-60),(-30,-100)]):
    ax=fig.add_subplot(1,3,k+1,projection='3d')
    for m,col in ((d2,'#e9c46a'),(c0,'#2a9d8f')):
        t=to_tm(m); ax.add_collection3d(Poly3DCollection(t.triangles, facecolor=col, edgecolor='k', linewidths=0.05))
    ax.set_xlim(130,170); ax.set_ylim(160,205); ax.set_zlim(150,190) if k<2 else None
    if k==2: ax.set_zlim(165,200)
    ax.set_box_aspect((40,45,40)); ax.view_init(el,az)
plt.savefig('_rev36b/try4.png', dpi=90)
