
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
sc = S.build()
rim = to_tm(sc["tank_rim"].man)
# sample rim surface densely
pts, _ = trimesh_pts = rim.sample(400000, return_index=True)
p = pts[(pts[:,0] < 80) & (np.abs(pts[:,1]-158.75) < 30)]
for z0 in np.arange(87.5, 103.0, 0.5):
    s = p[(p[:,2] >= z0) & (p[:,2] < z0+0.5)]
    if len(s): print(f"rim z {z0:.1f}-{z0+0.5:.1f}: X {s[:,0].min():.2f}..{s[:,0].max():.2f}")
# items above p06 bridge
for n, it in sc.items():
    if n.startswith("_"): continue
    tm = to_tm(it.man); bb = tm.bounds
    if bb[1][2] > 118 and bb[0][2] < 130 and bb[0][0] < 64 and bb[1][0] > -8:
        print("above:", n, np.round(bb,2).tolist(), it.grp)
