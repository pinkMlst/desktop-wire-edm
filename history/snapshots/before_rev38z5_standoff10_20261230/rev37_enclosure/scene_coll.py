import sys
sys.path.insert(0, "project files")
import numpy as np, scene_rev3 as S
from r3_lib import to_tm
for var in ("plate", "small"):
    sc = S.build(variant=var)
    ks = [k for k in sc if not k.startswith("_")]
    bus = [k for k in ks if k.startswith("bus_")]
    print(var, "items", len(ks), "bus", bus, "lid bb", np.round(sc["r3_17b"].bb, 2).tolist())
    for dx in np.arange(-70, 71, 10.0):
        mans = {}
        for k in ks:
            m = sc[k].man
            if sc[k].grp == "x": m = m.translate([float(dx), 0, 0])
            mans[k] = m
        bbs = {k: np.array(mans[k].bounding_box()) for k in ks}
        hits = []
        focus = bus + ["r3_17b", "r3_17a"]
        seen = set()
        for a in focus:
            for b in ks:
                if a == b or frozenset((a, b)) in seen: continue
                seen.add(frozenset((a, b)))
                A, B = bbs[a], bbs[b]
                if (A[3:] <= B[:3] + 1e-6).any() or (B[3:] <= A[:3] + 1e-6).any(): continue
                v = (mans[a] ^ mans[b]).volume()
                if v > 0.01: hits.append((a, b, round(v, 3)))
        print("  dx", dx, "hits", hits)
    if var == "small": break
