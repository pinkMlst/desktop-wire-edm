
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
sc = S.build()
tn = to_tm(sc["p06"].man)
cy = S.B.CY0
for nm, y in (("front", cy-20), ("rear", cy+20)):
  for x in (-4.0, 24.0):
    zs = np.arange(21.0, 40, 0.005)
    c = tn.contains(np.stack([np.full_like(zs, x), np.full_like(zs, y), zs],1))
    idx = np.where(np.diff(c.astype(int)) != 0)[0]
    print(nm, "x", x, "transitions z", np.round(zs[idx] + 0.0025, 3).tolist())
