"""Audit v2: Rev 2 wire feed with the wire at the exact tank Y midpoint (Y=149.35) and the 07/07b/07c carrier."""
import sys, json, math, time
sys.path.insert(0, "project files")
import numpy as np
from scene_wirefeed import build, C_Y_NOM
import build_wirefeed as wf

def aabb_hit(a, b, eps=1e-4):
    return np.all(a[0] < b[1] - eps) and np.all(b[0] < a[1] - eps)
MATED = {frozenset(x) for x in [
    ("motY","shaftY"),("shaftY","coupY"),("coupY","screwY"),("screwY","brgY"),("brgY","p04_Y"),
    ("motX","shaftX"),("shaftX","coupX"),("coupX","screwX"),("screwX","brgX"),("brgX","p04_X"),
    ("railY","carY"),("railX","carX"),("tank","tank_rim"),("tank","tank_cradle"),
    ("brg_front","bolt_front"),("nut_front","bolt_front"),("bolthead_front","bolt_front"),
    ("nut_rear","bolt_rear"),("bolthead_rear","bolt_rear"),("p09b","bolt_rear"),
    ("bolt_spool","bolthead_spool"),("bolt_spool","nut_adjust"),("bolt_spool","nut_lock"),("spool_supply","bolt_spool"),
    ("nozzle_power","ring_terminal"),("nozzle_power","washer_m6"),("nozzle_power","nut_m6"),("ring_terminal","washer_m6"),("washer_m6","nut_m6"),
    ("shaft_take","spool_take"),("motor_take","shaft_take"),("p10","shaft_take"),
]}
def make_overlaps(S, skip_wire_blank=True, skip_wire_all=False):
    names = list(S); out = []
    def mated(a, b):
        if frozenset((a, b)) in MATED: return True
        ka, kb = S[a].kind, S[b].kind
        if "wire" in (ka, kb):
            o = b if ka == "wire" else a; w = a if ka == "wire" else b
            if skip_wire_all: return True
            if S[o].kind == "hw" or o == "p09b": return True
            if w == "lead_black" and o in ("ring_terminal","washer_m6","nut_m6"): return True
        return False
    for i in range(len(names)):
        for j in range(i+1, len(names)):
            a, b = names[i], names[j]
            if mated(a, b): continue
            if not aabb_hit(S[a].bounds, S[b].bounds): continue
            v = (S[a].man ^ S[b].man).volume()
            if v > 0.05:
                tag = "KERF" if {a,b} == {"wire_cut","blank"} else ""
                out.append((a, b, round(float(v), 3), tag))
    return out

res = {}
t0 = time.time()
# ---------- nominal ----------
S, p = build()
ov = make_overlaps(S)
solid_ov = [o for o in ov if o[3] != "KERF"]
kerf = [o for o in ov if o[3] == "KERF"]
print("NOMINAL c=(165,%.2f) blank 80x80x50: solid overlaps:" % C_Y_NOM, solid_ov if solid_ov else "0.000 mm3", "| kerf:", kerf)
res["nominal_solid_overlaps"] = solid_ov; res["nominal_kerf_mm3"] = kerf[0][2] if kerf else 0.0
# ---------- plumb ----------
def midx(n): b = S[n].bounds; return 0.5*(b[0][0]+b[1][0])
xs = {n: midx(n) for n in ("nozzle_power","nozzle_guide","brg_front","wire_cut","p09b")}
dx = max(abs(xs[k]-xs["wire_cut"]) for k in xs); cut = S["wire_cut"].bounds; Hc = cut[1][2]-cut[0][2]
res["plumb_dx_mm"] = round(dx,4); res["plumb_deg"] = round(math.degrees(math.atan2(dx,Hc)),4); res["wire_y"] = wf.YW
ymid = 0.5*(cut[0][1]+cut[1][1])
print("PLUMB dx=%.4f over %.1f -> %.4f deg; wire Y=%.3f nozzle Y=%.3f bearing front tangent Y=%.3f" % (dx, Hc, res["plumb_deg"], ymid, wf.YW, S["brg_front"].bounds[0][1]))
# ---------- extreme poses ----------
yw = wf.YW
LO = yw - wf.POCK_Y1 + 0.5; HI = yw - wf.POCK_Y0 - 0.5     # c_y where kerf reaches the rails
XLO = 165 - wf.POCK_X + 0.0 ; 
poses = {
  "nominal": (165.0, C_Y_NOM), "y_front_edge(c_y max)": (165.0, HI), "y_rear_edge(c_y min)": (165.0, LO),
  "x_edge_left(c_x max)": (165.0 + wf.POCK_X - 0.5, C_Y_NOM), "x_edge_right(c_x min)": (165.0 - wf.POCK_X + 0.5, C_Y_NOM),
  "mech c_y=40": (165.0, 40.0), "mech c_y=130": (165.0, 130.0),
}
res["limits"] = dict(c_y_min=round(LO,2), c_y_max=round(HI,2))
pose_res = {}
GAP_PAIRS = [("blank","wire_return"),("p07c","wire_return"),("p07c","p09"),("p07c","p09b"),("p07c","p09d_A"),("p07c","p09d_B"),("p07c","brg_front"),("p07c","tank"),("p07c","tank_rim"),
             ("p07b","tank"),("p07b","tank_rim"),("p07b","p08"),("p07","p08"),("p07c","p08"),("blank","p08"),("blank","nozzle_power"),("p07b","p09"),("p07","tank_rim"),
             ("p07","nozzle_guide"),("p07","p08b"),("p07","spool_supply"),("p07b","wire_return"),("blank","tank"),("blank","tank_rim"),("p07c","wire_to_take")]
for nm, (cx, cy) in poses.items():
    for bsz in ((80.0,80.0,50.0),(84.0,84.0,50.0)):
        Sx, _ = build(c_x=cx, c_y=cy, blank=bsz)
        skip_all = nm.startswith("mech")
        o = make_overlaps(Sx)
        solid = [q for q in o if q[3] != "KERF"]
        gaps = {}
        for a, b in GAP_PAIRS:
            if a in Sx and b in Sx: gaps["%s|%s" % (a,b)] = round(float(Sx[a].man.min_gap(Sx[b].man, 60.0)), 2)
        pose_res[f"{nm} blank{int(bsz[0])}"] = dict(c=(round(cx,2), round(cy,2)), solid_overlaps=solid, kerf_mm3=sum(q[2] for q in o if q[3]=="KERF"), gaps=gaps)
        print(f"{nm:24s} c=({cx:.2f},{cy:.2f}) blank {bsz[0]:.0f}: solid overlaps =", solid if solid else "0.000 mm3", "| kerf", sum(q[2] for q in o if q[3]=="KERF"))
res["poses"] = pose_res
# ---------- 1D sweeps (solid overlaps only, wire/blank kerf allowed) ----------
def sweep(axis, vals):
    free = []; blk = {}
    for v in vals:
        Sx, _ = build(c_x=v if axis=="x" else 165.0, c_y=v if axis=="y" else C_Y_NOM)
        o = [q for q in make_overlaps(Sx, skip_wire_all=True) if q[3] != "KERF"]
        if not o: free.append(float(v))
        else: blk[float(v)] = o[:3]
    return free, blk
yf, yb = sweep("y", np.arange(30.0, 141.0, 2.0))
xf, xb = sweep("x", np.arange(100.0, 232.0, 2.0))
def rng(f): return (min(f), max(f)) if f else None
res["y_free_range"] = rng(yf); res["x_free_range"] = rng(xf)
print("\nc_y collision-free (solids only):", rng(yf), "first blocked below:", {k:v for k,v in yb.items() if k < (rng(yf) or (0,0))[0]} and list({k:v for k,v in yb.items() if k < rng(yf)[0]}.items())[-1:], "above:", [ (k,v) for k,v in yb.items() if k > rng(yf)[1]][:1])
print("c_x collision-free (solids only):", rng(xf), "below:", [(k,v) for k,v in xb.items() if k < rng(xf)[0]][-1:], "above:", [(k,v) for k,v in xb.items() if k > rng(xf)[1]][:1])
# ---------- envelope ----------
res["front_clear_Y"] = wf.Y_FRONT_LIP; res["return_Y"] = wf.Y_RET
res["throat_front"] = round(yw - wf.Y_FRONT_LIP, 2); res["throat_behind"] = round(wf.Y_RET - yw, 2)
res["pocket"] = dict(x=2*wf.POCK_X, y=wf.POCK_Y1-wf.POCK_Y0, z_bottom=wf.BLANK_Z0, z_top_waterline=90.0, z_thick_max=90.0-wf.BLANK_Z0)
print(json.dumps({k: res[k] for k in ("wire_y","throat_front","throat_behind","pocket","limits","plumb_deg")}, indent=1))
json.dump(res, open("project files","w"), indent=1, default=float)
print("done %.0fs" % (time.time()-t0))
