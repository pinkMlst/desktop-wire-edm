import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import YT_MIN, YT_MAX, YT_NOM, XW_MIN, XW_MAX
from importlib.machinery import SourceFileLoader
old = SourceFileLoader("bold", "project files").load_module()
dys = np.linspace(YT_MIN - YT_NOM, YT_MAX - YT_NOM, 45)
print("Y travel dy", dys[0], dys[-1], "X wire", XW_MIN, XW_MAX)
sc = S.build("plate")
old05 = old.build_05().mirror([1,0,0]).translate([300.0,0,0])
new05 = sc["p05"].man
XC = S.XC
print("XC", XC)
hits = []
for n in sc:
    if n.startswith("_") or n == "p05": continue
    it = sc[n]
    dxs = np.linspace(XW_MIN - XC, XW_MAX - XC, 31) if it.grp == "x" else [0.0]
    bn = bo = 0.0; where = None
    for dx in dxs:
        for dy in dys:
            b = it.man.translate([dx, dy if it.grp == "y" else 0.0, 0])
            vn = (new05.translate([0, dy, 0]) ^ b).volume()
            if vn > bn: bn = vn; where = (round(float(dx),2), round(float(dy),2))
            vo = (old05.translate([0, dy, 0]) ^ b).volume()
            bo = max(bo, vo)
    if bn > 1e-6 or bo > 1e-6:
        hits.append((n, round(bn,3), round(bo,3), where, it.grp, it.label))
for h in hits: print(h)
print("requested targets:")
for n in ("p08c","p09","p10","tank_rim","utable"):
    print("  ", n, [h[1:3] for h in hits if h[0]==n] or "no overlap")
