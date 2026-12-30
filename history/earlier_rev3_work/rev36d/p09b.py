import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
sc = S.build('plate')
m = sc['p09'].man
y, z = TK_Y+14.0, TK_Z-11.0
print('hole', y, z)
for d in (8.4, 10.0):
    v = cyl_x(d, 139.61, 220.0, y, z) ^ m
    tm = to_tm(v)
    for c in tm.split(only_watertight=False):
        print(' d', d, 'comp', np.round(c.bounds,2).tolist(), round(c.volume,2))
w = sc['wire_return'].man ^ box(130,170,270,292,120,160)
print('wire', np.round(w.bounding_box(),2))
# p09 section at X=150 near slots
tm = to_tm(m)
sec = tm.section(plane_origin=[150,0,0], plane_normal=[1,0,0])
for p in sec.discrete:
    p=np.array(p)
    if p[:,1].max() > 280 and p[:,2].max() > 120 and p[:,2].min() < 156:
        print('loop Y %.2f..%.2f Z %.2f..%.2f'%(p[:,1].min(),p[:,1].max(),p[:,2].min(),p[:,2].max()))
