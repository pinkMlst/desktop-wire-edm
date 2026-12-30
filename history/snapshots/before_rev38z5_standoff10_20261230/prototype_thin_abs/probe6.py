import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import box, from_tm
P='project files'
pl=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_lid_x1_world.stl',force='mesh'))
def cut(m, ax, v, eps=0.01):
    big=400
    if ax=='y': return m ^ box(-big,big,v,v+eps,-big,big)
    return m ^ box(v,v+eps,-big,big,-big,big)
for y in (378,379.6,380.5,381.2,381.45):
    t=E.to_tm(cut(pl,'y',y))
    print('lid Y',y, [np.round(c.bounds,2).tolist() for c in t.split(only_watertight=False) if c.bounds[0][0]<90 and c.bounds[1][0]>60 and c.bounds[0][2]<130])
for x in (74.0, 71.0, 68.5):
    t=E.to_tm(cut(pl,'x',x))
    print('lid X',x, [np.round(c.bounds,2).tolist() for c in t.split(only_watertight=False)])
