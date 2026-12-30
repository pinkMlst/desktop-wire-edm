import sys, pickle, numpy as np
sys.path.insert(0, "project files")
import build_rev3 as B
from r3_lib import *
M = pickle.load(open("project files","rb"))
def man(n): return from_tm(M[n])
new = {"p08": B.build_08(), "p08c": B.build_08c(), "p08d": B.build_08d(), "p10": B.build_10()}
# sanity: old pickle vs archived? compare bounds of unchanged
for n in ("p08e","p09"):
    print(n, np.round(M[n].bounds,2).tolist())
names = [n for n in M if n not in ("p08","p08c","p08d","p10")]
# hardware bolts for mount
def bolt(xx):
    # M3 x 20 socket head: shank dia 3 from Y 284.5 to 304.5, head dia 5.5 x 3.0 at Y 281.5..284.5; nut AF 5.43 (dia 6.27 corners) Y 300..302.4
    return cyl_y(3.0, 284.5, 304.5, xx, B.TK_MOUNT_Z), cyl_y(5.5, 281.5, 284.5, xx, B.TK_MOUNT_Z), tube_y(6.27, 3.0, 300.0, 302.4, xx, B.TK_MOUNT_Z)
def tube_y(do, di, y0, y1, x, z):
    return cyl_y(do, y0, y1, x, z) - cyl_y(di, y0-1, y1+1, x, z)
hw = {}
for i, xx in enumerate(B.TK_MOUNT_X):
    s, h, n = bolt(xx); hw[f"mnt_bolt{i}"] = s + h; hw[f"mnt_nut{i}"] = n
allp = dict(new); 
for n in names: allp[n] = man(n)
allp.update(hw)
keys = list(new) + list(hw)
bad = []
for a in keys:
    for b in allp:
        if a == b: continue
        if a in hw and b in hw: 
            if a.replace("nut","bolt") == b or b.replace("nut","bolt") == a: continue
        try:
            v = (allp[a] ^ allp[b]).volume()
        except Exception as e:
            v = -1
        if v > 0.01:
            bad.append((a, b, round(v, 2)))
print("overlaps:", bad)
# distances between mount hardware and neighbors
import trimesh
for h in hw:
    for b in ("spool_take", "motor_take", "shaft_take", "p08f", "p09", "wire_return", "ctie_f0", "ctie_f1", "p08c", "p08d"):
        d = M[b].bounds
        hb = to_tm(hw[h]).bounds
        # bbox gap
        gap = max(max(d[0][k]-hb[1][k], hb[0][k]-d[1][k]) for k in range(3))
        if gap < 6: 
            pa = trimesh.proximity.closest_point(M[b], to_tm(hw[h]).vertices)[1].min()
            pb = trimesh.proximity.closest_point(to_tm(hw[h]), M[b].vertices)[1].min()
            print(h, b, "approx dist", round(min(pa, pb), 2))
for b in ("spool_take", "motor_take", "shaft_take", "p08f", "p09", "wire_return", "ctie_f0", "p08c", "p08d", "p08"):
    if b in new:
        other = new[b]
    else:
        other = man(b)
    for a in ("p10",):
        if a == b: continue
        pa = trimesh.proximity.closest_point(to_tm(other), to_tm(new[a]).vertices)[1].min()
        pb = trimesh.proximity.closest_point(to_tm(new[a]), to_tm(other).vertices)[1].min()
        print("p10 to", b, round(min(pa,pb),2))
# contact area p10 foot to p08
