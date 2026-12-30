import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
sc = S.build()
sp = sc['spool_take'].man
print('spool bb', np.round(sp.bounding_box(),2))
for x in np.arange(140.6, 151.3, 1.0):
    s = sp ^ box(x, x+0.05, 200, 320, 100, 200)
    if s.volume()>0:
        bb=s.bounding_box(); print('x %.2f spool Y %.2f..%.2f Z %.2f..%.2f'%(x, bb[1],bb[4],bb[2],bb[5]))
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        y, z = TK_Y+dy, TK_Z+dz
        c = cyl_x(8.4, 139.6, 200.0, y, z)
        v = c ^ sp
        if v.volume()>0: print('hole', y, z, 'overlap x range', np.round(v.bounding_box(),2), 'vol', round(v.volume(),2))
