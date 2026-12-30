import sys, json, time
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
def aabb(a, b, eps=1e-3): return np.all(a[0] < b[1]-eps) and np.all(b[0] < a[1]-eps)
def run(S, poses, check_static_pairs_once=True, skip=None, verbose=True):
    names = [n for n in S if not n.startswith("_")]
    bad = {}
    kind = {n: S[n].kind for n in names}
    def mated(a, b):
        if frozenset((a, b)) in sc.MATED: return True
        ka, kb = kind[a], kind[b]
        if "wire" in (ka, kb):
            w, o = (a, b) if ka == "wire" else (b, a)
            if kind[o] in ("hw", "motor", "carr", "rail") : return True
            if kind[o] == "wire": return True
            if o == "p09b": return True
        if ka in ("hw","motor","rail","carr","bar") and kb in ("hw","motor","rail","carr","bar"): return True
        return False
    for pi, (xw, yt) in enumerate(poses):
        dx = xw - XC; dy = yt - YT_NOM
        bb = {}
        for n in names:
            it = S[n]; sh = np.array([dx if it.grp == "x" else 0.0, dy if it.grp == "y" else 0.0, 0.0])
            bb[n] = it.bb + sh
        for i in range(len(names)):
            for j in range(i+1, len(names)):
                a, b = names[i], names[j]
                ga, gb = S[a].grp, S[b].grp
                if ga == gb and pi > 0: continue      # rigid relative to each other: nominal only
                if mated(a, b): continue
                if skip and skip(a, b, xw, yt): continue
                if not aabb(bb[a], bb[b]): continue
                v = (sc.shifted(S[a], xw, yt) ^ sc.shifted(S[b], xw, yt)).volume()
                if v > 0.05:
                    tag = "KERF" if {a, b} == {"wire_cut", "blank"} else ""
                    bad.setdefault((a, b, tag), []).append((round(xw,1), round(yt,1), round(float(v),3)))
    return bad
if __name__ == "__main__":
    variant = sys.argv[1] if len(sys.argv) > 1 else "plate"
    mode = sys.argv[2] if len(sys.argv) > 2 else "nominal"
    S = sc.build(variant)
    if mode == "nominal": poses = [(XC, YT_NOM)]
    elif mode == "extremes": poses = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)]
    else:
        poses = [(XC, YT_NOM)] + [(float(x), float(y)) for x in np.linspace(XW_MIN, XW_MAX, 10) for y in np.linspace(YT_MIN, YT_MAX, 10)]
    skip = None
    if variant == "small":
        def skip(a, b, xw, yt):
            if "wire_cut" in (a, b) and ("crossbar" in (a, b)): return True
            return False
    t0 = time.time(); bad = run(S, poses, skip=skip)
    real = {k: v for k, v in bad.items() if k[2] != "KERF"}
    print(variant, mode, "poses", len(poses), "real overlap pairs", len(real), "kerf pairs", len(bad)-len(real), "%.0fs" % (time.time()-t0))
    for k, v in list(real.items())[:40]: print("  ", k[0], k[1], len(v), "poses; first", v[:2], "max", max(q[2] for q in v))
    json.dump({"|".join(k): v for k, v in bad.items()}, open(f"project files", "w"))
