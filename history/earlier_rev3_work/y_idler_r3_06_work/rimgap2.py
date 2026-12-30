
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
from scipy.spatial import cKDTree
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = to_tm(bold.build_06().mirror([1,0,0]).translate([300.0,0,0]))
tn = to_tm(sc["p06"].man)
rim = to_tm(sc["tank_rim"].man)
rp, _ = trimesh.sample.sample_surface(rim, 6000)
for nm, m0 in (("old", old06), ("new", tn)):
    pp, _ = trimesh.sample.sample_surface(m0, 6000)
    tree = cKDTree(rp)
    best = (1e9, None, None)
    for dy in np.linspace(-53.75, 53.75, 41):
        d, j = tree.query(pp + [0, dy, 0])
        i = int(np.argmin(d))
        if d[i] < best[0]: best = (float(d[i]), np.round(pp[i] + [0, dy, 0], 2).tolist(), round(float(dy), 2))
    print(nm, "sampled rim gap (upper bound)", round(best[0], 3), "p06 pt", best[1], "dy", best[2])
    # exact closest from those candidate points
    pq = trimesh.proximity.ProximityQuery(rim)
    cp, dd, _ = pq.on_surface(np.array([best[1]]))
    print("   exact rim dist from that p06 pt", round(float(dd[0]), 3), "rim pt", np.round(cp[0], 2).tolist())
