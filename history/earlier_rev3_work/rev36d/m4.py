import sys
sys.path.insert(0, 'project files')
import build_rev3 as B, scene_rev3 as S
from r3_lib import *
sc = S.build()
p10 = B.build_10()
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        y, z = TK_Y+dy, TK_Z+dz
        for d in (8.4, 10.0, 12.0):
            c = cyl_x(d, 139.6, 200.0, y, z)
            v = (c ^ p10).volume()
            vs = (c ^ sc['spool_take'].man).volume()
            print('hole Y %.1f Z %.1f d %.1f: p10 overlap %.2f spool %.2f' % (y, z, d, v, vs))
