
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
def show(n, origin, normal, keep, label):
    tm = to_tm(S[n].man)
    sec = tm.section(plane_origin=origin, plane_normal=normal)
    print(label)
    for e in sec.discrete:
        e = np.asarray(e)
        if keep(e): print("  loop", [tuple(np.round(p,1)) for p in e[::max(1,len(e)//14)]])
# power: section at Z=119.25, X>236
show("p11", [0,0,119.25], [0,0,1], lambda e: e[:,0].max() > 238 and e[:,0].min() > 225 and (e[:,1].max()-e[:,1].min())<60, "p11 Z=119.25")
# logic: section at X=80 near Z>160
show("p13", [80.0,0,0], [1,0,0], lambda e: e[:,2].max() > 163 and (e[:,2].max()-e[:,2].min())<40, "p13 X=80")
