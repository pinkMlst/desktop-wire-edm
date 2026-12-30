"""Rev 3.3e supply-wire audit (carriage spool): swept wire (d 0.8) vs EVERY part (incl. hardware, except its own spool and F3), over 105 poses x spool fill levels and axial positions,
plus exact entry angles onto F3 (vertical descent angle, horizontal fleet angle, combined side-load angle), plumb, and carriage-wire offsets."""
import sys, json, math, time
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
names = [n for n in S if not n.startswith("_") and S[n].kind != "wire"]
OWN = {"pul_F3", "bolt_F3", "nut_F3", "spool_supply", "felt_spool", "washer_spool", "bolt_spool", "nut_adjust", "nozzle_guide", "brg_front", "nozzle_power", "blank", "crossbar", "clamp0", "clamp1"}
poses = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)] + [(float(x), float(y)) for x in np.linspace(XW_MIN, XW_MAX, 10) for y in np.linspace(YT_MIN, YT_MAX, 10)]
RU_ALL = [(r, u) for r in (SP_R_EMPTY, 17.5, SP_R_FULL, SP_R_FULL_BIG) for u in (-16.0, 0.0, 16.0)]
RU_POSE = [(SP_R_EMPTY, -16.0), (SP_R_EMPTY, 16.0), (SP_R_FULL_BIG, -16.0), (SP_R_FULL_BIG, 16.0), (17.5, 0.0)]
def unit(v): v = np.array(v, float); return v / np.linalg.norm(v)
def ang(u, v): return math.degrees(math.acos(max(-1, min(1, float(np.dot(unit(u), unit(v)))))))
gaps = {}; overl = {}; worst = dict(plumb=0.0)
t0 = time.time()
# ---- exact angles onto F3 ----
rows = []
for r, u in RU_ALL:
    xw = XC
    stat, span, carr = sc.wire_polys(xw, r, u)
    run = np.array(carr[1]) - np.array(carr[0])            # spool contact -> F3 contact (3D)
    yz = np.array([0.0, run[1], run[2]])
    beta = math.degrees(math.atan2(-run[2], -run[1]))      # descent angle of the run in the F3 groove plane (YZ)
    fleet = math.degrees(math.atan2(abs(run[0]), np.linalg.norm(yz)))   # horizontal (axial) fleet angle out of the groove plane
    side = ang(run, yz)                                    # combined out-of-plane (side-load) angle at F3
    rows.append(dict(r=r, u=u, beta_deg=round(beta, 2), fleet_deg=round(fleet, 2), side_deg=round(side, 2), run_mm=round(float(np.linalg.norm(run)), 1)))
for xw in np.linspace(XW_MIN, XW_MAX, 150):
    for r, u in ((SP_R_EMPTY, 16.0), (SP_R_FULL_BIG, -16.0)):
        stat, span, carr = sc.wire_polys(float(xw), r, u)
        d = np.array(carr[-1]) - np.array(carr[-2]); worst["plumb"] = max(worst["plumb"], ang(d, [0, 0, -1]))
        worst["xerr"] = max(worst.get("xerr", 0.0), abs(carr[-1][0] - xw), abs(carr[-2][0] - xw))
        worst["yerr"] = max(worst.get("yerr", 0.0), abs(carr[-1][1] - YW))
def check(xw, yt, rus):
    for (r, u) in rus:
        stat, span, carr = sc.wire_polys(xw, r, u)
        W = [sc.poly3(carr)]
        if (r, u) == rus[0]: W.append(sc.shifted(S["wire_cut"], xw, yt))
        for wi, w in enumerate(W):
            wb = np.array([w.bounding_box()[:3], w.bounding_box()[3:]])
            for n in names:
                if n in OWN: continue
                it = S[n]; sh = sc.shifted(it, xw, yt); b = np.array([sh.bounding_box()[:3], sh.bounding_box()[3:]])
                if np.all(wb[0] - 6 < b[1]) and np.all(b[0] < wb[1] + 6):
                    g = w.min_gap(sh, 6.0)
                    if g < gaps.get(n, (99,))[0]: gaps[n] = (round(float(g), 2), round(xw, 1), round(yt, 1), r, u)
                    if np.all(wb[0] < b[1]) and np.all(b[0] < wb[1]):
                        v = (w ^ sh).volume()
                        if v > 1e-4: overl.setdefault(n, []).append((round(xw, 1), round(yt, 1), r, u, round(float(v), 4)))
check(XC, YT_NOM, [x for x in RU_ALL if x[0] <= 23.0])   # 48 mm spool only
gaps48 = dict(gaps); gaps.clear()
check(XC, YT_NOM, RU_ALL)                      # every fill level and axial position at the nominal pose (incl. 60 mm spool)
for (xw, yt) in poses: check(xw, yt, RU_POSE)  # extremes of fill level and axial position at every pose
print("poses", len(poses), "%.0fs" % (time.time() - t0))
print("OVERLAPS (wire vs any part):", {k: (len(v), v[:1]) for k, v in overl.items()} or "none")
tight = sorted(gaps.items(), key=lambda kv: kv[1][0])[:14]
print("tightest wire gaps mm:", tight)
watch = {k: gaps.get(k, ("none",)) for k in ("screwX", "nutX_flange", "p08e", "p08f", "p08", "p08c", "p08d", "p10", "motor_take", "spool_take", "p09")}
print("lead-screw / tower / cradle wire gaps (min over all fill levels):", watch)
print("48 mm spool only, min wire gaps (screw, nut flange, tower, cradle):", {k: gaps48.get(k, ("none",)) for k in ("screwX","nutX_flange","p08e","p08f","p10")})
print("ENTRY ANGLES onto F3:"); [print("  ", r) for r in rows]
res = dict(gaps48={k: gaps48.get(k) for k in ('screwX','nutX_flange','p08e','p08f','p10')}, poses=len(poses), fill_axial_cases=len(RU_ALL), overlaps={k: v[:3] for k, v in overl.items()}, tightest=[(k, v) for k, v in tight], watch=watch, entry=rows,
           beta_max_deg=max(r["beta_deg"] for r in rows), beta_min_deg=min(r["beta_deg"] for r in rows), fleet_max_deg=max(r["fleet_deg"] for r in rows), side_max_deg=max(r["side_deg"] for r in rows),
           plumb_deg_max=round(worst["plumb"], 6), carriage_wire_x_err_mm=round(worst["xerr"], 6), carriage_wire_y_err_mm=round(worst["yerr"], 6))
print(json.dumps({k: v for k, v in res.items() if k not in ("overlaps", "tightest", "watch", "entry")}, indent=1))
json.dump(res, open("project files", "w"), indent=1)
