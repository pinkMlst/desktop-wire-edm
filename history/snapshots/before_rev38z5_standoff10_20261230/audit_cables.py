"""cable envelope audit: swept tube (r = strand offset + radius) vs every part at the nominal pose, 4 extremes and the 10x10 grid, plus cable-cable"""
import sys, json, time
sys.path.insert(0, "project files")
import numpy as np
from manifold3d import Manifold, Mesh
import scene_rev3 as sc
import cables_rev3 as cb
from r3_lib import *
MATED = {("spark_black", "lead_black")}
TERMS = {"lb_t12v", "lb_tgate", "lb_tsense", "pb_tpsu", "pb_tsense", "pb_tgate", "pb_tspark"}
ENDS = {("w_%s_p" % k, "w221p") for k in ("pump","worm","logic","shield","supply")} | {("w_%s_g" % k, "w221g") for k in ("pump","worm","logic","shield","supply")} | {("lead_hv", "res50w"), ("drok_pos", "res50w"), ("drok_pos", "psu_post_pos"), ("lead_drok_neg", "psu_post_neg"), ("v12_shield", "shield_term"), ("v12_supply", "s12"),
        ("v12_pump", "pump12"), ("v12_worm", "motor_take"), ("mot_x", "motX"), ("mot_y", "motY"), ("mot_x", "shield_motor_pins"), ("mot_y", "shield_motor_pins")}
def _ends(c): return {tuple(round(v, 1) for v in c["nodes"][0][:3]), tuple(round(v, 1) for v in c["nodes"][-1][:3])}
def junction(a, b, EN): return bool(EN[a] & EN[b])
def exempt(c, n):
    if (c, n) in MATED or (c, n) in ENDS: return True
    if n in TERMS and (c.startswith("st_") or c in ("sense_pair", "gate_gnd", "spark_trunk", "psu_pair", "v12_logic")): return True
    return False
SAME_BUNDLE = {frozenset(p) for p in [("spark_trunk", "spark_red"), ("spark_trunk", "spark_black"), ("spark_red", "spark_black")]}
def tube_man(c, xw, yt):
    pts, _ = cb.centerline(c, xw, yt); V, F = cb.sweep(pts, cb.env_r(c), 12)
    m = Manifold(Mesh(vert_properties=V.astype(np.float32), tri_verts=F.astype(np.uint32)))
    return m, pts
def run(S, poses):
    names = [n for n in S if not n.startswith("_")]; cabs = cb.cables(); EN = {c["n"]: _ends(c) for c in cabs}
    DYN = {c['n']: any(nd[3] in 'xy' for nd in c['nodes']) for c in cabs}; sbb0 = {}
    bad = {}; gaps = {}; lens = {c["n"]: [] for c in cabs}; taut = []
    for pi, (xw, yt) in enumerate(poses):
        shifted = {n: sc.shifted(S[n], xw, yt) for n in names}
        sbb = {n: np.array([shifted[n].bounding_box()[:3], shifted[n].bounding_box()[3:]]) for n in names}
        if pi == 0: sbb0 = {n: sbb[n].copy() for n in names}
        tm = {}
        for c in cabs:
            m, pts = tube_man(c, xw, yt)
            if m.is_empty() or m.volume() <= 0: print("BAD TUBE", c["n"], m.status())
            tm[c["n"]] = m; lens[c["n"]].append(cb.length(pts))
            _, info = cb.centerline(c, xw, yt); taut += [(c["n"], xw, yt) for q in info if q["taut"]]
            bb = np.array([m.bounding_box()[:3], m.bounding_box()[3:]])
            for n in names:
                if exempt(c["n"], n): continue
                if pi > 0 and not DYN[c['n']] and np.allclose(sbb[n], sbb0[n]): continue
                b = sbb[n]
                if np.all(bb[0] - 8 < b[1]) and np.all(b[0] < bb[1] + 8):
                    g = m.min_gap(shifted[n], 8.0)
                    k = (c["n"], n); 
                    if g < gaps.get(k, (99, 0, 0))[0]: gaps[k] = (round(float(g), 2), round(xw, 1), round(yt, 1))
                    if np.all(bb[0] < b[1]) and np.all(b[0] < bb[1]):
                        v = (m ^ shifted[n]).volume()
                        if v > 0.01: bad.setdefault(k, []).append((round(xw, 1), round(yt, 1), round(float(v), 3)))
        for i in range(len(cabs)):
            for j in range(i + 1, len(cabs)):
                a, b = cabs[i]["n"], cabs[j]["n"]
                if frozenset((a, b)) in SAME_BUNDLE or junction(a, b, EN): continue
                if pi > 0 and not DYN[a] and not DYN[b]: continue
                v = (tm[a] ^ tm[b]).volume()
                if v > 0.01: bad.setdefault((a, b), []).append((round(xw, 1), round(yt, 1), round(float(v), 3)))
                g = tm[a].min_gap(tm[b], 8.0)
                if g < gaps.get((a, b), (99, 0, 0))[0]: gaps[(a, b)] = (round(float(g), 2), round(xw, 1), round(yt, 1))
    return bad, gaps, lens, taut
if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "extremes"
    S = sc.build("plate")
    if mode == "nominal": poses = [(XC, YT_NOM)]
    elif mode == "extremes": poses = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)]
    else: poses = [(XC, YT_NOM)] + [(float(x), float(y)) for x in np.linspace(XW_MIN, XW_MAX, 10) for y in np.linspace(YT_MIN, YT_MAX, 10)]
    t0 = time.time(); bad, gaps, lens, taut = run(S, poses)
    print(mode, "poses", len(poses), "overlap pairs", len(bad), "taut", len(taut), "%.0fs" % (time.time() - t0))
    for k, v in bad.items(): print("  OVERLAP", k, len(v), "poses first", v[:2], "max", max(q[2] for q in v))
    print("tightest gaps (mm):")
    for k, v in sorted(gaps.items(), key=lambda kv: kv[1][0])[:14]: print("  ", k, v)
    print("lengths mm:", {k: (round(min(v)), round(max(v))) for k, v in lens.items()})
    json.dump(dict(mode=mode, poses=len(poses), overlaps={"|".join(k): v for k, v in bad.items()}, gaps={"|".join(k): v for k, v in gaps.items()}, lengths={k: [min(v), max(v)] for k, v in lens.items()}, taut=len(taut)), open("project files" % mode, "w"))
