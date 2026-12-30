import sys
sys.path.insert(0, 'project files')
import build_rev3 as B
from r3_lib import *
import numpy as np
m = B.build_09()
print('p09 bb', np.round(m.bounding_box(),2))
# material thickness around Z 139 at X 150: front face
for z in (130, 135, 139, 143):
    s = m ^ box(149.9,150.1, 280, 293, z, z+0.05)
    print('z', z, np.round(s.bounding_box(),2))
