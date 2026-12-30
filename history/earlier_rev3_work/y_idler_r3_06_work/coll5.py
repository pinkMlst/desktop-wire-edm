
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
new06 = sc["p06"].man
tn = to_tm(new06)
print("new bounds", np.round(tn.bounds,3).tolist(), "vol", round(tn.volume/1000,3), "wt", tn.is_watertight, "wind", tn.is_winding_consistent, "bodies", tn.body_count)
dys = np.linspace(-53.75, 53.75, 45)
worse = []; any_hit = []
for n in sc:
    if n.startswith("_") or n == "p06": continue
    it = sc[n]
    for dx in ((-76.0,-74.0,-72.0,-70.0,-35.0,0.0,35.0,73.0) if it.grp == "x" else (0.0,)):
        vn = vo = 0
        for dy in dys:
            b = it.man.translate([dx, dy if it.grp=="y" else 0, 0])
            vn = max(vn, (new06.translate([0,dy,0]) ^ b).volume())
            vo = max(vo, (old06.translate([0,dy,0]) ^ b).volume())
        if vn > 1e-6 or vo > 1e-6:
            any_hit.append((n, dx, round(vn,3), round(vo,3)))
            if vn > vo + 1e-3: worse.append((n, dx))
print("overlaps (item, dx, new, old):")
for a in any_hit: print("  ", a)
print("worse than old:", worse)
# gaps from new p06 to tank/rim/frame over sweep using trimesh proximity on surface samples
for n in ("tank_rim","tank","bar_L","bar_F","bar_Rr","col_L","col_R","utable","beam"):
    tm = to_tm(sc[n].man)
    pts = tm.sample(60000)
    best = 1e9
    for dy in np.linspace(-53.75, 53.75, 13):
        m = tn.copy(); m.apply_translation([0, dy if sc[n].grp=="y" else -dy, 0])
        # points of other in p06 frame
        d = trimesh.proximity.signed_distance(m, pts)
        # also p06 vertices to other
        d2 = trimesh.proximity.closest_point(tm, m.vertices)[1].min()
        best = min(best, float(d.max()), float(d2))
    print("min gap", n, round(best, 3))
# centered hardware positions
for n in ("rollR0","rspcI0","rspcO0","rollR1","rspcI1","rspcO1"):
    print(n, np.round(to_tm(sc[n].man).bounds,3).tolist())
for n in ("rollR0","rspcI0","rspcO0"):
    print(n, "overlap with p06", round((sc[n].man ^ new06).volume(),4))
