import sys, json, math, glob
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
names = [n for n in S if not n.startswith("_")]
poses_ext = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)]
poses_grid = [(float(x), float(y)) for x in np.linspace(XW_MIN, XW_MAX, 10) for y in np.linspace(YT_MIN, YT_MAX, 10)] + [(XC, YT_NOM)]
# ---- plumbness: wire_cut axis tilt, plus nozzle/bearing axis alignment ----
def axis_tilt(m):
    V = np.asarray(m.to_mesh().vert_properties)[:, :3]
    z0, z1 = V[:, 2].min(), V[:, 2].max()
    top = V[V[:, 2] > z1 - 0.05][:, :2].mean(0); bot = V[V[:, 2] < z0 + 0.05][:, :2].mean(0)
    return math.degrees(math.atan2(float(np.hypot(*(top - bot))), z1 - z0)), top, bot
plumb = []
for xw, yt in poses_ext + poses_grid:
    w = sc.shifted(S["wire_cut"], xw, yt)
    tilt, top, bot = axis_tilt(w)
    cen = {}
    for n in ("nozzle_power", "nozzle_guide", "brg_front"):
        bb = sc.shifted(S[n], xw, yt).bounding_box(); cen[n] = ((bb[0]+bb[3])/2, (bb[1]+bb[4])/2)
    off = max(max(abs(cen[n][0]-top[0]), abs(cen[n][1]-top[1])) for n in ("nozzle_power","nozzle_guide")); off = max(off, abs(cen["brg_front"][0]-top[0]))
    plumb.append(dict(xw=round(xw,2), yt=round(yt,2), tilt_deg=round(tilt,6), wire_xy=[round(float(top[0]),4), round(float(top[1]),4)], max_axis_offset_mm=round(float(off),4)))
max_tilt = max(p["tilt_deg"] for p in plumb); max_off = max(p["max_axis_offset_mm"] for p in plumb)
print("plumb poses", len(plumb), "max tilt deg", max_tilt, "max nozzle/bearing axis offset mm", max_off)
# wire X = XW at every pose?
print("wire X equals commanded X: max err", max(abs(p["wire_xy"][0]-p["xw"]) for p in plumb), "wire Y err", max(abs(p["wire_xy"][1]-YW) for p in plumb))
# ---- min clearance at extreme poses between moving groups and others ----
cl = {}
for xw, yt in poses_ext:
    sh = {n: sc.shifted(S[n], xw, yt) for n in names}
    bb = {n: S[n].bb + np.array([[ (xw-XC) if S[n].grp=="x" else 0, (yt-YT_NOM) if S[n].grp=="y" else 0, 0]]*2) for n in names}
    for i, a in enumerate(names):
        for b in names[i+1:]:
            if S[a].grp == S[b].grp: continue
            if "wire" in (S[a].kind, S[b].kind) and False: continue
            if S[a].kind == "wire" or S[b].kind == "wire": continue
            pad = 8.0
            if not (np.all(bb[a][0] < bb[b][1] + pad) and np.all(bb[b][0] < bb[a][1] + pad)): continue
            g = sh[a].min_gap(sh[b], 8.0)
            key = a + "|" + b
            if key not in cl or g < cl[key][0]: cl[key] = (round(float(g), 2), round(xw,1), round(yt,1))
tight = sorted(cl.items(), key=lambda kv: kv[1][0])[:15]
for k, v in tight: print("gap", v[0], "mm", k, "at xw,yt", v[1], v[2])
# ---- aggregate prior overlap audits ----
agg = {}
for f in sorted(glob.glob("project files") + glob.glob("project files")):
    d = json.load(open(f)); real = {k: v for k, v in d.items() if not k.endswith("|KERF")}
    agg[f.split("/")[-1]] = dict(real_overlap_pairs=len(real), real_overlap_mm3=0.0 if not real else max(q[2] for v in real.values() for q in v), kerf_only_pairs=len(d)-len(real))
print(json.dumps(agg, indent=1))
cab = {m: json.load(open("project files" % m)) for m in ("nominal", "extremes", "grid")}
wire = json.load(open("project files"))
json.dump(dict(wire_audit=wire, cable_audits={m: dict(poses=d["poses"], overlap_pairs=len(d["overlaps"]), taut_poses=d["taut"]) for m, d in cab.items()}, cable_lengths_mm=cab["grid"]["lengths"],
  cable_tightest_gaps_mm=sorted([(k, v[0]) for k, v in cab["grid"]["gaps"].items()], key=lambda q: q[1])[:14], envelope=dict(wire_X_travel=[XW_MIN, XW_MAX], table_Y_travel=[YT_MIN, YT_MAX], part_depth_Y=D_CUT, cut_Z=[41, 95]),
  overlap_audits=agg, plumb_max_tilt_deg=max_tilt, plumb_max_axis_offset_mm=max_off, plumb_poses=len(plumb),
  tightest_clearances_mm=[dict(pair=k, gap=v[0], xw=v[1], yt=v[2]) for k, v in tight]), open("project files", "w"), indent=1)
