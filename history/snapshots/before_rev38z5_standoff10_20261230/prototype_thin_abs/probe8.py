import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import box, cyl_y, from_tm
P='project files'
pl=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_lid_x1_world.stl',force='mesh'))
for z in (124,83):
    ring = (cyl_y(11.8, 381.0, 381.399, 74.0, z, 64) - cyl_y(6.6, 380.9, 381.5, 74.0, z, 64))
    print(z, 'material in boss ring just below lid inner face mm3', round(float((pl ^ ring).volume()),3))
    t=E.to_tm(pl ^ cyl_y(12.5, 381.0, 381.3999, 74.0, z, 64))
    print('   bounds', np.round(t.bounds,3).tolist() if len(t.faces) else None, 'vol', round(t.volume,3) if len(t.faces) else 0)
