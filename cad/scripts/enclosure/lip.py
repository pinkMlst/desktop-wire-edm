import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import *
lid = E.build_lid()
tm = to_tm(lid)
print('lid bounds', tm.bounds.round(3).tolist(), 'vol', round(tm.volume,1))
# sections: look at locating lip extents in logic bay
for y in (379.6, 380.5, 381.3):
    s = tm.section(plane_origin=[0,y,0], plane_normal=[0,1,0])
    if s is None: continue
    p2, T = s.to_planar()
    polys = p2.polygons_full
    print('Y', y, 'npolys', len(polys))
    for p in polys:
        b = p.bounds
        if b[0] < 120:
            print('   outer', np.round(b,2).tolist(), 'holes', len(p.interiors), [np.round(h.bounds,2).tolist() for h in p.interiors])
