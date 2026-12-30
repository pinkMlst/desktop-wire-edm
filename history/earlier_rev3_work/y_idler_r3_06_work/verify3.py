
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm, box
from importlib.machinery import SourceFileLoader
bold = SourceFileLoader("bold", "project files").load_module()
mo = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
mn = S.B.build_06().mirror([1,0,0]).translate([300.0,0,0])
seat = box(56.2, 63.2, 100, 220, 40.9, 41.0 + 1e-3)  # thin slab just at seat? use slice via intersection volume of leg region
for nm, m in (("old", mo), ("new", mn)):
    slab = m ^ box(50, 70, 100, 220, 41.0, 41.02)
    t = to_tm(slab)
    print(nm, "slab Z41..41.02 vol", round(slab.volume(),3), "X", round(t.bounds[0][0],3), round(t.bounds[1][0],3))
    slab2 = m ^ box(56.2, 63.2, 100, 220, 41.0, 41.02)
    print(nm, "contact over table X56.2..63.2 area", round(slab2.volume()/0.02, 2))
d = (mo ^ box(56.2, 63.2, 100, 220, 41.0, 58.0)) - mn
d2 = (mn ^ box(56.2, 63.2, 100, 220, 41.0, 58.0)) - mo
print("leg region X56.2..63.2 Z41..58 old-minus-new", round(d.volume(),4), "new-minus-old", round(d2.volume(),4))
# bolt holes positions
