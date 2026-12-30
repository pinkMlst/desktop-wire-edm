import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh
for f in ("prototype_thin_abs_enclosure_lid_x1_world.stl","prototype_thin_abs_enclosure_base_x1_world.stl"):
    t=trimesh.load(f,force="mesh")
    print(f)
    for c in sorted(t.split(only_watertight=False), key=lambda c:-c.volume):
        print('   vol', round(c.volume,1), np.round(c.bounds,2).tolist())
