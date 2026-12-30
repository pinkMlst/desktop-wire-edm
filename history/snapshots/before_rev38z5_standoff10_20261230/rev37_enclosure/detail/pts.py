
import sys
sys.path.insert(0, "project files")
sys.path.insert(0, "project files")
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import to_tm
LID = trimesh.load(E.OUTD + "r3_17b_unified_enclosure_lid_x1.stl")
R = trimesh.transformations.rotation_matrix(np.pi, [0, 0, 1], [150.0, 362.1, 105.0])
pts = np.array([[90, 373, 124, 1],[90, 373, 83, 1],[80, 371, 103.5, 1],[60, 384.2, 62, 1],[240, 384.2, 148, 1]], float)
q = (R @ pts.T).T
q[:,0] += 190
print(np.round(q, 1))
print('lid bounds', LID.bounds.round(2).tolist())
