import sys, numpy as np
sys.path.insert(0, "project files")
from r3_lib import *
import build_rev3 as B
for args in ((True,), (True, 3.0, 3.0), (False,)):
    f = wire_fan(*args); t = to_tm(f); print(args, np.round(t.bounds,2).tolist())
# fan cross-section extents at Y 292 plane: sample by intersection with thin slab
for y in (284, 288, 292, 296, 300):
    f = wire_fan(True) ^ box(0, 300, y-0.05, y+0.05, 0, 300)
    t = to_tm(f)
    print("fan gable at Y", y, np.round(t.bounds,2).tolist() if len(t.vertices) else None)
for y in (288, 292, 296):
    f = wire_fan(True, 3.0, 3.0) ^ box(0, 300, y-0.05, y+0.05, 0, 300)
    t = to_tm(f)
    print("fan10 gable at Y", y, np.round(t.bounds,2).tolist() if len(t.vertices) else None)
