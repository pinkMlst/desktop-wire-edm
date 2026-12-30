import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
old = SourceFileLoader("bold", "project files").load_module()
old05 = old.build_05().mirror([1,0,0]).translate([300.0,0,0])
add = sc["p05"].man - old05
print("added bounds", np.round(to_tm(add).bounds,2).tolist())
print("blank bounds", np.round(to_tm(sc["blank"].man).bounds,2).tolist(), "grp", sc["blank"].grp)
print("utable bounds", np.round(to_tm(sc["utable"].man).bounds,2).tolist())
print("p05 bounds", np.round(to_tm(sc["p05"].man).bounds,2).tolist())
for k in sc:
    if "blank" in k or "clamp" in k or "strap" in k: print(k, sc[k].grp, np.round(to_tm(sc[k].man).bounds,2).tolist(), sc[k].label)
