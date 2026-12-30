import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
old = SourceFileLoader("bold", "project files").load_module()
sc = S.build("plate")
old05 = old.build_05().mirror([1,0,0]).translate([300.0,0,0])
new05 = sc["p05"].man
add = new05 - old05
for n, dx, dy in (("p08c", 73.0, 19.55), ("lead_black", 73.0, -9.77), ("blank", 0.0, -48.86), ("p08c", 73.0, 0.0)):
    it = sc[n]
    b = it.man.translate([dx, dy if it.grp == "y" else 0.0, 0])
    x = new05.translate([0, dy, 0]) ^ b
    xa = add.translate([0, dy, 0]) ^ b
    print(n, dx, dy, "vol", round(x.volume(),2), "added-part vol", round(xa.volume(),2), "bounds", np.round(to_tm(x).bounds,2).tolist() if x.volume()>0 else None)
    print("   target bounds at pose", np.round(to_tm(b).bounds,2).tolist())
# split added pieces
print("added bounds", np.round(to_tm(add).bounds,2).tolist())
