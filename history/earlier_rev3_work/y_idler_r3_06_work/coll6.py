
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
dys = np.linspace(-53.75, 53.75, 45)
moving = ["p06"] + [f"{p}{i}" for i in (0,1) for p in ("rollR","rspcI","rspcO","rboltR","rboltHR","rnutR")]
res = {}
for mn in moving:
    m = sc[mn].man
    for n in sc:
        if n.startswith("_") or n in moving or n == "utable" and mn != "p06": continue
        if n in moving: continue
        it = sc[n]
        for dx in ((-76.0,-74.0,-72.0,-70.0,-35.0,0.0,35.0,73.0) if it.grp == "x" else (0.0,)):
            vn = 0
            for dy in dys:
                b = it.man.translate([dx, dy if it.grp=="y" else 0, 0])
                vn = max(vn, (m.translate([0,dy,0]) ^ b).volume())
            if vn > 1e-6:
                vo = None
                if mn == "p06":
                    vo = max((old06.translate([0,dy,0]) ^ it.man.translate([dx, dy if it.grp=="y" else 0, 0])).volume() for dy in dys)
                res[(mn, n, dx)] = (round(vn,3), None if vo is None else round(vo,3), it.label)
for k, v in res.items(): print(k, v)
print("done")
# gaps via manifold: grow? use trimesh closest point with few samples
tn = to_tm(sc["p06"].man)
for n in ("tank_rim","tank","bar_L","utable","col_L","blank"):
    tm = to_tm(sc[n].man)
    pts, _ = trimesh.sample.sample_surface(tm, 3000)
    best = 1e9
    for dy in np.linspace(-53.75, 53.75, 9):
        m = tn.copy(); m.apply_translation([0, dy if sc[n].grp=="y" else -dy, 0])
        best = min(best, float(trimesh.proximity.closest_point(m, pts)[1].min()), float(trimesh.proximity.closest_point(tm, m.vertices)[1].min()))
    print("min gap", n, round(best, 3))
