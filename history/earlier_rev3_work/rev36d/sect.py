import sys
sys.path.insert(0, 'project files')
import build_rev3 as B
from r3_lib import *
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
m = B.build_08()
for y in (293.0, 296.0, 298.5):
    cs = m.slice(y)  # ?
print(dir(m)[:0])
# cross-section at constant Y: use trimesh section
tm = to_tm(m)
sec = tm.section(plane_origin=[0,296.0,0], plane_normal=[0,1,0])
for p in sec.discrete:
    p = np.array(p)
    print('loop X %.1f..%.1f Z %.1f..%.1f n=%d' % (p[:,0].min(), p[:,0].max(), p[:,2].min(), p[:,2].max(), len(p)))
