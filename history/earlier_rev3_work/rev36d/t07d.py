import sys
sys.path.insert(0, 'project files')
import build_rev3 as B
from r3_lib import *
import numpy as np
m = B.build_07()
print('eng bb', np.round(m.bounding_box(),2), 'vol', round(m.volume(),1))
tm = to_tm(m)
def loops(sec, ax):
    out=[]
    for p in sec.discrete:
        p=np.array(p); out.append(tuple(round(float(v),2) for v in (p[:,ax[0]].min(), p[:,ax[0]].max(), p[:,ax[1]].min(), p[:,ax[1]].max())))
    return sorted(out)
yt = YT_NOM
for z, lab in ((34.0,'floor'), (36.5,'channel'), (40.0,'mouth')):
    print(lab, 'Z', z, loops(tm.section(plane_origin=[0,0,z], plane_normal=[0,0,1]), (0,1)))
