import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S, build_rev3 as B
from r3_lib import *
import numpy as np
sc = S.build('plate')
for n in ('p05','p06'):
    m = sc[n].man ^ box(-10,310,90,230,32.9,41.1)
    print(n, 'slice near table', np.round(m.bounding_box(),2))
# leg bolt holes in table: vertical holes
tm = to_tm(B.build_07())
sec = tm.section(plane_origin=[0,0,37.0], plane_normal=[0,0,1])
for p in sec.discrete:
    p=np.array(p); print('loop X %.2f..%.2f Y %.2f..%.2f'%(p[:,0].min(),p[:,0].max(),p[:,1].min(),p[:,1].max()))
