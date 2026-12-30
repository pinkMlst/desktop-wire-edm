
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
for n in ("p10","axle_nut","tank_rim","tank"):
    print(n, sc[n].grp, sc[n].label, np.round(to_tm(sc[n].man).bounds,2).tolist())
dys = np.linspace(-53.75, 53.75, 45)
for n in ("p10","axle_nut"):
  for dx in (-76.0, -73.0, 0.0, 73.0):
    worst_old = 0; worst_new = 0
    for dy in dys:
        b = sc[n].man.translate([dx, dy if sc[n].grp=="y" else 0, 0])
        worst_old = max(worst_old, (old06.translate([0,dy,0]) ^ b).volume())
        worst_new = max(worst_new, (sc["p06"].man.translate([0,dy,0]) ^ b).volume())
    print(n, "dx", dx, "max overlap old", round(worst_old,3), "new", round(worst_new,3))
# check new vs old p06 overlap with everything at nominal and extremes, report differences
names = [n for n in sc if not n.startswith("_") and n != "p06"]
res = {}
for dy in dys:
    for n in names:
        it = sc[n]
        for dx in ((-76.0,-38.0,0.0,38.0,73.0) if it.grp=="x" else (0.0,)):
            b = it.man.translate([dx, dy if it.grp=="y" else 0, 0])
            vn = (sc["p06"].man.translate([0,dy,0]) ^ b).volume()
            if vn > 1e-6:
                vo = (old06.translate([0,dy,0]) ^ b).volume()
                k = (n, dx)
                res.setdefault(k, [0,0]); res[k][0] = max(res[k][0], vn); res[k][1] = max(res[k][1], vo)
print("overlaps new p06 (max new, max old):")
for k,v in res.items(): print(" ", k, [round(x,3) for x in v], sc[k[0]].label)
if not res: print("  none")
