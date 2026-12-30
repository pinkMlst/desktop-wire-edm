import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np, trimesh
sc = S.build('plate')
sp = to_tm(sc['spool_take'].man)
for (yy, zz, nm) in ((TK_Y-14, TK_Z-11, 'bottom front'), (TK_Y+14, TK_Z-11, 'bottom rear'), (TK_Y-14, TK_Z+29, 'top front'), (TK_Y+14, TK_Z+29, 'top rear')):
    # sample spool surface points
    pts = sp.vertices
    d = np.sqrt((pts[:,1]-yy)**2 + (pts[:,2]-zz)**2)
    # also sample edges
    pts2, _ = trimesh.sample.sample_surface(sp, 200000)
    d2 = np.sqrt((pts2[:,1]-yy)**2 + (pts2[:,2]-zz)**2)
    print(nm, 'min radial dist to spool surface %.2f (clear dia %.2f)' % (d2.min(), 2*d2.min()))
print('spool bb', np.round(sp.bounds,2).tolist())
