import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh
from shapely.geometry import Polygon
import enclosure37_unified as E
b=E.build_base(); l=E.build_lid()
for n,m in (('base',b),('lid',l)):
    t=E.to_tm(m); print(n, t.is_watertight, t.body_count, round(t.volume/1000,3), np.round(t.bounds,2).tolist())
tb=E.to_tm(b); tl=E.to_tm(l)
def sec(t,origin,normal):
    s=t.section(plane_origin=origin,plane_normal=normal)
    if s is None: print('none'); return
    p,_=s.to_planar()
    for poly in p.polygons_full:
        print(' outer', np.round(poly.bounds,2).tolist(), 'area', round(poly.area,1))
        for h in poly.interiors:
            print('   hole', np.round(Polygon(h).bounds,2).tolist())
print('base section Y=346 (X,Z)'); sec(tb,[0,346,0],[0,1,0])
print('base section Z=105 (X,Y)'); sec(tb,[0,0,105],[0,0,1])
print('lid section Y=381.0 (X,Z)'); sec(tl,[0,381.0,0],[0,1,0])
print('lid section Y=370 (X,Z)'); sec(tl,[0,370,0],[0,1,0])
