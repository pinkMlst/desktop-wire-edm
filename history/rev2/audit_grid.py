
import sys, json, time
sys.path.insert(0,'project files')
import numpy as np
from audit_wirefeed_lib import make_overlaps
from scene_wirefeed import build
t0=time.time(); bad=[]; n=0
for cx in np.arange(122,213,10.0):
    for cy in np.arange(40,131,10.0):
        S,_=build(c_x=float(cx),c_y=float(cy),blank=(84,84,50))
        o=[q for q in make_overlaps(S, skip_wire_all=True) if q[3]!='KERF']
        n+=1
        if o: bad.append((float(cx),float(cy),o[:3]))
print('poses',n,'with overlaps',len(bad),bad[:5],'%.0fs'%(time.time()-t0))
json.dump(dict(poses=n,bad=bad),open('project files','w'),default=float)
