
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
dys = np.linspace(-53.75, 53.75, 45)
for dx in (-76.0, -72.0):
  for n in ("p10","p08c"):
    for nm, m in (("old", old06), ("new", sc["p06"].man)):
        tot = None
        for dy in dys:
            it = (m.translate([0,dy,0]) ^ sc[n].man.translate([dx,0,0]))
            if it.volume() > 1e-6:
                tot = it if tot is None else tot + it
        if tot is not None:
            print(dx, n, nm, "overlap bounds", np.round(to_tm(tot).bounds,2).tolist(), "vol", round(tot.volume(),1))
print("p10 bounds", np.round(to_tm(sc["p10"].man).bounds,2).tolist())
