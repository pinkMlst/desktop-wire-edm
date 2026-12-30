"""Compare the two 90-degree tank orientations (hose clip position) against the stem and the Y-table risers over the full travel."""
import sys, json, math
sys.path.insert(0,'project files'); sys.path.insert(0,'project files')
import numpy as np, trimesh
import scene_rev3 as sc, audit_rev3 as A
import scene_rev2 as srr
from r3_lib import *
poses = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)] + [(float(x), float(y)) for x in np.linspace(XW_MIN, XW_MAX, 10) for y in np.linspace(YT_MIN, YT_MAX, 10)]
zt = 100.4
res = {}
rim0 = from_tm(srr.load_stl(srr.RIMS + "edm_tank_top_rim_installed_orientation.stl"))
clip0 = rim0 ^ box(80, 112, 70, 94.45, -14, -0.5)          # hose clip body in the Rev 2 (landscape, rear) frame
for orient in ("ccw", "cw"):
    S = sc.build("plate", orient)
    bad = A.run(S, poses)
    real = {k: v for k, v in bad.items() if k[2] != "KERF"}
    ang = 90.0 if orient == "ccw" else -90.0
    Rm = np.eye(4); Rm[:3, :3] = srr.Rz(ang); T = np.eye(4); T[:3, 3] = [TX, TY, zt]
    clip = from_tm(to_tm(clip0).apply_transform(T @ Rm))
    cb = clip.bounding_box()
    names = [n for n in S if not n.startswith("_")]
    gaps = {}
    for n in names:
        it = S[n]
        if it.kind in ("wire",) and n not in ("wire_return",): continue
        if it.grp == "": 
            # static: only report a few relevant ones
            if n not in ("tank", "tank_rim"): continue
        worst = (1e9, None)
        for xw, yt in poses:
            m = sc.shifted(it, xw, yt)
            bb = m.bounding_box()
            if (bb[0] > cb[3] + 40 or bb[3] < cb[0] - 40 or bb[1] > cb[4] + 40 or bb[4] < cb[1] - 40 or bb[2] > cb[5] + 40 or bb[5] < cb[2] - 40): continue
            g = clip.min_gap(m, 40.0)
            if g < worst[0]: worst = (g, (round(xw, 1), round(yt, 1)))
        if worst[1] is not None: gaps[n] = worst
        elif it.grp: gaps[n] = (">40", None)
    # plan distance from clip to the cut region (wire X range x full part Y span) and to the blank footprint
    plan = dict(clip_x=[round(cb[0], 2), round(cb[3], 2)], clip_y=[round(cb[1], 2), round(cb[4], 2)], clip_z=[round(cb[2], 2), round(cb[5], 2)])
    dx_cut = max(XW_MIN - cb[3], cb[0] - XW_MAX, 0.0)
    plan["x_gap_to_wire_range"] = round(float(dx_cut), 2)
    plan["blank_overlap_x_mm"] = round(float(max(0.0, min(cb[3], BL_X1) - max(cb[0], BL_X0))), 2)
    res[orient] = dict(real_overlap_pairs={f"{k[0]}|{k[1]}": len(v) for k, v in real.items()}, clip=plan, min_gaps={k: v for k, v in sorted(gaps.items(), key=lambda kv: (kv[1][0] if not isinstance(kv[1][0], str) else 1e9))[:12]})
    print(orient, json.dumps(res[orient], indent=1, default=str))
json.dump(res, open("project files", "w"), indent=1, default=str)
