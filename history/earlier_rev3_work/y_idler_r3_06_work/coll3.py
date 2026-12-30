
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm, XW_MIN, XW_MAX, XC
from importlib.machinery import SourceFileLoader
sc = S.build()
bold = SourceFileLoader("bold", "project files").load_module()
old06 = bold.build_06().mirror([1,0,0]).translate([300.0,0,0])
print("wire X travel", XW_MIN, XW_MAX, "dx", XW_MIN-XC, XW_MAX-XC)
dys = np.linspace(-53.75, 53.75, 45)
xs_items = [n for n in sc if not n.startswith("_") and sc[n].grp == "x"]
print("x items", xs_items)
for dx in np.arange(-76, -40, 2.0):
    row = []
    for n in xs_items:
        vn = vo = 0
        for dy in dys:
            b = sc[n].man.translate([dx, 0, 0])
            vn = max(vn, (sc["p06"].man.translate([0,dy,0]) ^ b).volume())
            vo = max(vo, (old06.translate([0,dy,0]) ^ b).volume())
        if vn > 1e-6 or vo > 1e-6: row.append((n, round(vn,2), round(vo,2)))
    print("dx", dx, "wire X", round(dx+XC,1), row)
# static + y items overlaps
for n in sc:
    if n.startswith("_") or n == "p06" or sc[n].grp == "x": continue
    vn = vo = 0
    for dy in dys:
        b = sc[n].man.translate([0, dy if sc[n].grp=="y" else 0, 0])
        vn = max(vn, (sc["p06"].man.translate([0,dy,0]) ^ b).volume())
        vo = max(vo, (old06.translate([0,dy,0]) ^ b).volume())
    if vn > 1e-6 or vo > 1e-6: print("overlap", n, round(vn,3), round(vo,3))
print("static/y scan done")
