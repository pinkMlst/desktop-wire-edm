import sys
sys.path.insert(0, 'project files')
import build_rev3 as B
from r3_lib import *
import numpy as np
m = B.build_08()
print('p08 bb', np.round(m.bounding_box(),2), 'vol', round(m.volume(),1))
tm = to_tm(m)
sec = tm.section(plane_origin=[0,296.0,0], plane_normal=[0,1,0])
for p in sec.discrete:
    p = np.array(p)
    print('Y296 loop X %.1f..%.1f Z %.1f..%.1f' % (p[:,0].min(), p[:,0].max(), p[:,2].min(), p[:,2].max()))
sec = tm.section(plane_origin=[0,296.0,0], plane_normal=[0,0,1])
for zz in (144.0, 182.0):
    s = tm.section(plane_origin=[0,0,zz], plane_normal=[0,0,1])
    for p in s.discrete:
        p=np.array(p)
        if p[:,0].min() > 160 and p[:,1].min() > 290: print('Z', zz, 'slot loop X %.2f..%.2f Y %.2f..%.2f' % (p[:,0].min(), p[:,0].max(), p[:,1].min(), p[:,1].max()))
# old holes removed?
for xx in B.TK_MOUNT_X:
    print('old hole X', xx, 'open?' , (m ^ cyl_y(3.0, 293, 299, xx, 178.0)).volume() < 1.0, 'probe solid vol', round((m ^ cyl_y(3.0, 293, 299, xx, 178.0)).volume(),2))
