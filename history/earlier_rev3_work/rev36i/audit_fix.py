
import sys, hashlib
import numpy as np, trimesh
sys.path.insert(0, "project files")
import r3_lib as L, build_rev3 as B, scene_rev3 as S

def check_scene(variant):
    sc = S.build(variant=variant)
    items = {k: v for k, v in sc.items() if hasattr(v, "man")}
    bbs = {k: it.man.bounding_box() for k, it in items.items()}
    keys = list(items.keys())
    hits = []
    for i in range(len(keys)):
        a = keys[i]; ba = bbs[a]
        for j in range(i + 1, len(keys)):
            b = keys[j]
            if frozenset((a, b)) in S.MATED: continue
            if items[a].kind == "wire" or items[b].kind == "wire": continue
            bb = bbs[b]
            if ba[3] <= bb[0] + 1e-3 or bb[3] <= ba[0] + 1e-3: continue
            if ba[4] <= bb[1] + 1e-3 or bb[4] <= ba[1] + 1e-3: continue
            if ba[5] <= bb[2] + 1e-3 or bb[5] <= ba[2] + 1e-3: continue
            v = (items[a].man ^ items[b].man).volume()
            if v > 0.05:
                hits.append((a, b, round(v, 3)))
    rel = [h for h in hits if any(x in h[:2] for x in ("p08c", "p08d"))]
    print(f"Scene [{variant}]: {len(items)} items, collisions {len(hits)}, involving 08c/08d {len(rel)}", hits[:8])
    return sc

sc = check_scene("plate")
check_scene("small")

def dist(a, b):
    ta, tb = L.to_tm(a), L.to_tm(b)
    # sample vertices both ways
    d1 = trimesh.proximity.closest_point(tb, ta.vertices)[1]
    d2 = trimesh.proximity.closest_point(ta, tb.vertices)[1]
    return float(min(d1.min(), d2.min()))

names = list(sc.keys())
print("scene keys", [k for k in names if any(s in k.lower() for s in ("pul", "wire", "f3", "motor", "fan"))])
p08c = sc["p08c"].man
p08d = sc["p08d"].man
for k in names:
    if not hasattr(sc[k], "man"):
        continue
    if k in ("p08c", "p08d"):
        continue
    kl = k.lower()
    if any(s in kl for s in ("pul", "wire", "f3", "motor", "fan", "bolt")):
        va = (p08c ^ sc[k].man).volume()
        vb = (p08d ^ sc[k].man).volume()
        if va > 0.01 or vb > 0.01 or any(s in kl for s in ("pul_f3", "wire", "motor", "fan")):
            try:
                da = dist(p08c, sc[k].man)
                db = dist(p08d, sc[k].man)
            except Exception as e:
                da = db = str(e)
            print(f"{k}: overlap08c {va:.3f} overlap08d {vb:.3f} dist08c {da} dist08d {db}")

R = "project files"
for f, orient in (("r3_08c_upper_nozzle_holder_x1.stl","xface"), ("r3_08d_upper_arm_x1.stl","yrear")):
    md5 = hashlib.md5(open(R+f,"rb").read()).hexdigest()
    tm = trimesh.load(R+f)
    ov = B.check_overhangs(tm)
    print(f, "md5", md5, "ext", np.round(tm.extents,2).tolist(), "vol", round(tm.volume/1000,3), "wt", tm.is_watertight, "bodies", tm.body_count, "ovh", ov)
