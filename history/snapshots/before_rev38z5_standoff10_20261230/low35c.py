import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
t=to_tm(S["wire_return"].man)
v=t.vertices
v=v[(v[:,1]>165)&(v[:,1]<197)&(v[:,2]<30)]
r=np.hypot(v[:,1]-181.0, v[:,2]-17.5)
print("return verts near bearing r min/max", r.min().round(3), r.max().round(3), "x", v[:,0].min().round(3), v[:,0].max().round(3))
ang=np.degrees(np.arctan2(v[:,2]-17.5, v[:,1]-181.0))
for a0 in range(-180,180,20):
    m=(ang>=a0)&(ang<a0+20)
    if m.any(): print(a0, "r", r[m].min().round(3), r[m].max().round(3))
