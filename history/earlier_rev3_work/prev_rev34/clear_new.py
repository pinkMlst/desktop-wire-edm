
import sys, json; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
names = [n for n in S if not n.startswith("_")]
new = [n for n in names if n.startswith(("psu_","uno_","shield_","a4988","p15"))]
grp_new = {"PSU": [n for n in new if n.startswith("psu_")], "Uno stack + tray": [n for n in new if not n.startswith("psu_")]}
poses = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)]
res = {}
for g, mem in grp_new.items():
    best = {}
    for xw, yt in poses:
        for n in names:
            if n in new: continue
            for m in mem:
                bb1 = S[m].bb; sh = sc.shifted(S[n], xw, yt).bounding_box(); bb2 = np.array([sh[:3], sh[3:]])
                if not (np.all(bb1[0] < bb2[1] + 40) and np.all(bb2[0] < bb1[1] + 40)): continue
                gp = S[m].man.min_gap(sc.shifted(S[n], xw, yt), 40.0)
                if gp < best.get(n, (999,))[0]: best[n] = (round(float(gp), 1), m, xw, yt)
    res[g] = sorted(best.items(), key=lambda kv: kv[1][0])[:6]
    print(g); [print("  ", k, v) for k, v in res[g]]
json.dump({g: [(k, v[0]) for k, v in r] for g, r in res.items()}, open("project files", "w"))
