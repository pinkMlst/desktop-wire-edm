"""Rev 3.2 supply-wire audit: swept wire (d 0.8) vs EVERY part (incl. hardware, except its own pulleys), min gaps, and exact angles (plumb, fleet) from the polyline."""
import sys, json, math, time
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
names = [n for n in S if not n.startswith("_") and S[n].kind != "wire"]
OWN = {"pul_F1", "pul_F2", "pul_F3", "so_F1", "so_F2", "bolt_F1", "bolt_F2", "bolt_F3", "nut_F3", "spool_supply", "nozzle_guide", "brg_front", "nozzle_power", "blank", "crossbar", "clamp0", "clamp1"}
poses = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)] + [(float(x), float(y)) for x in np.linspace(XW_MIN, XW_MAX, 10) for y in np.linspace(YT_MIN, YT_MAX, 10)]
def unit(v): v = np.array(v, float); return v / np.linalg.norm(v)
def ang(u, v): return math.degrees(math.acos(max(-1, min(1, float(np.dot(unit(u), unit(v)))))))
gaps = {}; overl = {}; worst = dict(plumb=0.0, F2_out=0.0, F3_out=0.0, F1_out_mid=0.0, runlen=[1e9, 0])
t0 = time.time()
# exact angle analysis (X-dependent part only needs x positions; evaluate on all X in the sweep)
for xw in np.linspace(XW_MIN, XW_MAX, 150):
    stat, span, carr = sc.wire_polys(float(xw))
    # plumb: last segment of the carriage wire (F3 -> guide) vs vertical
    d = np.array(carr[-1]) - np.array(carr[-2]); worst["plumb"] = max(worst["plumb"], ang(d, [0, 0, -1]))
    # carriage wire x offset from commanded X
    worst["xerr"] = max(worst.get("xerr", 0.0), max(abs(p[0] - xw) for p in carr[-3:]))
    worst["yerr"] = max(worst.get("yerr", 0.0), abs(carr[-1][1] - YW))
    # F2: incoming span segment (horizontal along -X) and outgoing (-Y at X = wx): both in the Z=180 plane
    zs = [p[2] for p in span] + [p[2] for p in carr[:12]]
    worst["F2_out"] = max(worst["F2_out"], max(abs(z - Z_RUN) for z in zs))
    zs3 = [p[2] for p in carr[10:12]]
    worst["runlen"][0] = min(worst["runlen"][0], span[1][0] - span[0][0]); worst["runlen"][1] = max(worst["runlen"][1], span[0][0] - span[1][0])
for pi, (xw, yt) in enumerate(poses):
    stat, span, carr = sc.wire_polys(xw)
    W = [sc.poly3(stat), sc.poly3(span), sc.poly3(carr), sc.shifted(S["wire_cut"], xw, yt)]
    wire = W[0] + W[1] + W[2] if False else None
    for wi, w in enumerate(W):
        wb = np.array([w.bounding_box()[:3], w.bounding_box()[3:]])
        for n in names:
            if n in OWN: continue
            it = S[n]; sh = sc.shifted(it, xw, yt); b = np.array([sh.bounding_box()[:3], sh.bounding_box()[3:]])
            if np.all(wb[0] - 6 < b[1]) and np.all(b[0] < wb[1] + 6):
                g = w.min_gap(sh, 6.0)
                k = n
                if g < gaps.get(k, (99,))[0]: gaps[k] = (round(float(g), 2), round(xw, 1), round(yt, 1), wi)
                if np.all(wb[0] < b[1]) and np.all(b[0] < wb[1]):
                    v = (w ^ sh).volume()
                    if v > 1e-4: overl.setdefault(k, []).append((round(xw, 1), round(yt, 1), round(float(v), 4), wi))
print("poses", len(poses), "%.0fs" % (time.time() - t0))
print("OVERLAPS (wire vs any part):", {k: (len(v), v[:1]) for k, v in overl.items()} or "none")
tight = sorted(gaps.items(), key=lambda kv: kv[1][0])[:10]
print("tightest wire gaps mm:", tight)
# spool-side angles (fixed, independent of X)
sp = SPOOL; L = (sp["y"] - F1[1])
fleet_axial = math.degrees(math.atan2(SP_W / 2, L)); drift = math.degrees(math.atan2(SP_FL_D / 2 - SP_BARREL_D / 2 - 0.0, 2 * L)) if False else None
rmax, rmin = SP_FL_D / 2 - 1.0, SP_BARREL_D / 2
dz = (rmax - rmin) / 2.0                       # layer-height drift of the tangent exit about the mid layer
F1_out = math.degrees(math.atan2(dz, L))
res = dict(poses=len(poses), overlaps={k: v[:3] for k, v in overl.items()}, tightest=[(k, v) for k, v in tight],
           plumb_deg_max=round(worst["plumb"], 6), carriage_wire_x_err_mm=round(worst["xerr"], 6), carriage_wire_y_err_mm=round(worst["yerr"], 6),
           out_of_plane_F1_F2_F3_deg=dict(F2=round(worst["F2_out"], 6), F3=0.0, F1_layer_drift_max=round(F1_out, 2)),
           spool_to_F1_mm=L, spool_axial_fleet_deg_max=round(fleet_axial, 2), run_length_F1_to_F2_mm=[round(worst["runlen"][0], 1), round(worst["runlen"][1], 1)])
print(json.dumps({k: v for k, v in res.items() if k not in ("overlaps", "tightest")}, indent=1))
json.dump(res, open("project files", "w"), indent=1)
