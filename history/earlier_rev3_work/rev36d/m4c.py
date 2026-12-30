import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S, build_rev3 as B
from r3_lib import *
import numpy as np
sc = S.build('plate')
p10 = B.build_10()
y, z = TK_Y+14.0, TK_Z-11.0
for n, m in (('p09', sc['p09'].man), ('spool_take', sc['spool_take'].man), ('wire_return', sc['wire_return'].man)):
    v = cyl_x(8.4, 139.61, 220.0, y, z) ^ m
    print(n, np.round(v.bounding_box(),2))
# radial clearance of each lower hole axis to spool surface: sample
for (yy, zz) in ((TK_Y-14, TK_Z-11), (TK_Y+14, TK_Z-11)):
    print('hole', yy, zz)
# dia 12 top rear hit
v = cyl_x(12.0, 139.61, 220.0, TK_Y+14, TK_Z+29) ^ p10
print('p10 dia12 top rear', np.round(v.bounding_box(),2), round(v.volume(),2))
# what radius is fully clear for top rear
for d in (10.5, 11.0, 11.5):
    print(' d', d, round((cyl_x(d, 139.61, 220.0, TK_Y+14, TK_Z+29) ^ p10).volume(),2))
# bottom rear: max clear radius vs p09
for d in (4.0, 5.0, 6.0, 7.0, 8.0):
    o = []
    for n in ('p09','spool_take','wire_return'):
        vv = (cyl_x(d, 139.61, 220.0, y, z) ^ sc[n].man).volume()
        if vv > 0.01: o.append((n, round(vv,2)))
    vv = (cyl_x(d, 139.61, 220.0, y, z) ^ p10).volume()
    if vv > 0.01: o.append(('p10', round(vv,2)))
    print(' bottom rear d', d, o)
for d in (4.0, 5.0, 6.0, 7.0, 8.0):
    o = []
    for n in ('p09','spool_take','wire_return'):
        vv = (cyl_x(d, 139.61, 220.0, TK_Y-14, TK_Z-11) ^ sc[n].man).volume()
        if vv > 0.01: o.append((n, round(vv,2)))
    print(' bottom front d', d, o)
