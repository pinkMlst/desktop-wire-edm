
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = to_tm(bold.build_06().mirror([1,0,0]).translate([300.0,0,0]))
tn = to_tm(sc["p06"].man)
rim = to_tm(sc["tank_rim"].man)
pts, _ = trimesh.sample.sample_surface(rim, 20000)
for nm, m0 in (("old", old06), ("new", tn)):
    best = (1e9, None, None)
    for dy in np.linspace(-53.75, 53.75, 25):
        m = m0.copy(); m.apply_translation([0, -dy, 0])  # rim static, move rim into table frame
        cp, d, tri = trimesh.proximity.closest_point(m, pts)
        i = int(np.argmin(d))
        if d[i] < best[0]: best = (float(d[i]), np.round(pts[i],2).tolist(), round(float(dy),2), np.round(cp[i],2).tolist())
        # p06 vertices
        cp2, d2, _ = trimesh.proximity.closest_point(rim, m0.vertices + [0, dy, 0])
        j = int(np.argmin(d2))
        if d2[j] < best[0]: best = (float(d2[j]), np.round(cp2[j],2).tolist(), round(float(dy),2), np.round(m0.vertices[j] + [0,dy,0],2).tolist())
    print(nm, "rim min gap", round(best[0],3), "rim pt", best[1], "dy", best[2], "p06 pt", best[3])
