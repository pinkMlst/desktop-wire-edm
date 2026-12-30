import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
import build_rev3 as B
from r3_lib import to_tm, prism_xz, YT_MIN, YT_MAX, YT_NOM, XW_MIN, XW_MAX
sc = S.build("plate")
cy = B.CY0
rl0 = B.TB_X1 - B.LEG_W   # 236.8 inboard face of r3_06 drop leg (pre-mirror)
y0, y1 = cy - 30.0, cy + 30.0
thick = prism_xz([(rl0, 56.0), (rl0 - 3.0, 59.0), (rl0 - 3.0, 118.0), (rl0, 118.0)], y0, y1)
p06 = sc["p06"].man
print("p06 bounds", np.round(to_tm(p06).bounds,2).tolist())
print("thick pre bounds", np.round(to_tm(thick).bounds,2).tolist())
# scene placement of p06: compare build_06 bounds with scene
b06 = B.build_06()
print("build06 bounds", np.round(to_tm(b06).bounds,2).tolist())
mir = b06.mirror([1,0,0]).translate([300.0,0,0])
print("mirrored build06 bounds", np.round(to_tm(mir).bounds,2).tolist())
# choose placement matching scene
def close(a, b): return np.allclose(to_tm(a).bounds, to_tm(b).bounds, atol=0.01)
if close(b06, p06):
    th = thick; print("placement: as built")
elif close(mir, p06):
    th = thick.mirror([1,0,0]).translate([300.0,0,0]); print("placement: mirrored")
else:
    raise SystemExit("placement unknown")
print("thick scene bounds", np.round(to_tm(th).bounds,2).tolist())
print("thick outside p06 vol", round((th - p06).volume(),2), "of", round(th.volume(),2))
new06 = p06 + th
dys = np.linspace(YT_MIN - YT_NOM, YT_MAX - YT_NOM, 45)
XC = S.XC
hits = []
for n in sc:
    if n.startswith("_") or n == "p06": continue
    it = sc[n]
    dxs = np.linspace(XW_MIN - XC, XW_MAX - XC, 31) if it.grp == "x" else [0.0]
    bn = bo = 0.0; where=None
    for dx in dxs:
        for dy in dys:
            b = it.man.translate([dx, dy if it.grp == "y" else 0.0, 0])
            vn = (new06.translate([0, dy, 0]) ^ b).volume()
            if vn > bn: bn = vn; where=(round(float(dx),2), round(float(dy),2))
            bo = max(bo, (p06.translate([0, dy, 0]) ^ b).volume())
    if bn > 1e-6 or bo > 1e-6:
        hits.append((n, round(bn,3), round(bo,3), where, it.grp, it.label))
for h in hits: print(h)
