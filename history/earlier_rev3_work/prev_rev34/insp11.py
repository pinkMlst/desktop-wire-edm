
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
def show(n, origin, normal, keep, label):
    tm = to_tm(S[n].man)
    sec = tm.section(plane_origin=origin, plane_normal=normal)
    print(label)
    if sec is None: print("  none"); return
    for e in sec.discrete:
        e = np.asarray(e)
        if keep(e):
            # reduce to corner points
            pts=[]; 
            for i,p in enumerate(e):
                a=e[i-1]; b=e[(i+1)%len(e)]
                v1=p-a; v2=b-p
                if np.linalg.norm(np.cross(v1,v2))>1e-3: pts.append(tuple(np.round(p[[0,1]] if abs(normal[2])>0 else p[[1,2]],1)))
            print("  loop", pts[:24])
for z in (125.5, 138.0, 112.5):
    show("p11", [0,0,z], [0,0,1], lambda e: e[:,0].max() > 238 and e[:,0].min() > 225, "p11 Z=%.2f"%z)
for x in (86.0, 92.5):
    show("p13", [x,0,0], [1,0,0], lambda e: e[:,2].max() > 163 and (e[:,2].max()-e[:,2].min())<40, "p13 X=%.1f"%x)
