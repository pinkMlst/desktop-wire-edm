
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
sc = S.build()
for n in ("tank_rim", "tank", "p06"):
    tm = to_tm(sc[n].man)
    print(n, "bounds", np.round(tm.bounds, 2).tolist())
rim = to_tm(sc["tank_rim"].man)
# section at Y=158.75 (left side), list x ranges of rim material per z band
for z in np.arange(88.0, 102.9, 1.0):
    sec = rim.section(plane_origin=[0, 158.75, 0], plane_normal=[0, 1, 0])
    if sec is None: continue
    pts = sec.vertices
    sel = pts[(np.abs(pts[:, 2] - z) < 0.6) & (pts[:, 0] < 150)]
    if len(sel):
        print(f"rim z~{z:.1f} left X {sel[:,0].min():.2f}..{sel[:,0].max():.2f}")
# finer: slice horizontally
for z in (88.0, 90, 92, 94, 96, 98, 100, 101, 102, 102.5):
    s = rim.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    if s is None: print("z", z, "none"); continue
    p = s.vertices; p = p[(p[:, 0] < 150) & (np.abs(p[:, 1] - 158.75) < 40)]
    if len(p): print(f"rim slice z={z}: left X {p[:,0].min():.2f}..{p[:,0].max():.2f}")
tank = to_tm(sc["tank"].man)
for z in (90, 95, 100):
    s = tank.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p = s.vertices; p = p[(p[:, 0] < 150)]
    print(f"tank slice z={z}: left X {p[:,0].min():.2f}..{p[:,0].max():.2f}")
