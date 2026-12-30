
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
sc = S.build()
tn = to_tm(sc["p06"].man)
for n in ("tank_rim","tank","bar_L","bar_F","bar_Rr","col_L","col_R","utable","beam","blank"):
    tm = to_tm(sc[n].man)
    pts = tm.sample(8000)
    best = 1e9
    for dy in np.linspace(-53.75, 53.75, 13):
        m = tn.copy(); m.apply_translation([0, dy if sc[n].grp=="y" else -dy, 0])
        d = trimesh.proximity.closest_point(m, pts)[1].min()
        d2 = trimesh.proximity.closest_point(tm, m.vertices)[1].min()
        best = min(best, float(d), float(d2))
    print("min gap", n, round(best, 3))
for n in ("rollR0","rspcI0","rspcO0","rollR1","rspcI1","rspcO1"):
    print(n, np.round(to_tm(sc[n].man).bounds,3).tolist(), "overlap p06", round((sc[n].man ^ sc["p06"].man).volume(),4))
# rim gap specifically in slot: rim outer X 46.6 vs slot walls
