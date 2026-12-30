import sys
sys.path.insert(0, 'project files')
import build_rev3 as B, scene_rev3 as S
from r3_lib import *
import numpy as np
w = wire_fan(True, mx=3.0, mz=3.0)
print('fan bb', np.round(w.bounding_box(),2))
for y in (284, 287, 289, 291.5):
    s = w ^ box(100,200,y,y+0.05,150,230)
    if s.volume()>0: print('fan at Y', y, np.round(s.bounding_box(),2))
sc=S.build()
for n in ('p08d','p08'):
    s = sc[n].man ^ box(139.6,174,282,292,180,200)
    print(n, np.round(s.bounding_box(),2))
# p08d underside near rear
tm = to_tm(sc['p08d'].man)
for x in (141, 150, 160, 167, 171):
    for y in (283, 287, 290):
        locs, _, _ = tm.ray.intersects_location([[x,y,180]], [[0,0,1]])
        zs = sorted(round(float(l[2]),2) for l in locs)
        print('p08d ray x',x,'y',y,'z hits',zs[:3])
