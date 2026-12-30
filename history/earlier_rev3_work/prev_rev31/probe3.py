
import sys; sys.path.insert(0,'project files')
import numpy as np, scene_rev3 as sc
from r3_lib import *
S=sc.build('plate')
rim=to_tm(S['tank_rim'].man)
V=rim.vertices
m=(V[:,1]>236)&(V[:,1]<246.6)&(V[:,2]>87)
print(m.sum(), np.unique(np.round(V[m][:,0],0)).tolist())
# print boxes: slice at several X
for x in (100,165,200,240,250,255,260,266,270,280):
    sec=rim.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
    if sec is None: print(x,'none'); continue
    VV=sec.vertices; mm=(VV[:,1]>230)
    pts=np.unique(np.round(VV[mm][:,1:],1),axis=0)
    print(x, pts[pts[:,0]<248].tolist()[:8])
