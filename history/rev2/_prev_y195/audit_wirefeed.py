"""3D interference + plumb + travel + envelope audit for Rev 2 with the new wire-feed assembly."""
import sys, json, math
sys.path.insert(0, "project files")
import numpy as np
from scene_wirefeed import build
import build_wirefeed as wf

S, p = build()
names = list(S)
def aabb_hit(a, b, eps=1e-4):
    return np.all(a[0] < b[1] - eps) and np.all(b[0] < a[1] - eps)

MATED = {frozenset(x) for x in [
    ("motY","shaftY"),("shaftY","coupY"),("coupY","screwY"),("screwY","brgY"),("brgY","p04_Y"),
    ("motX","shaftX"),("shaftX","coupX"),("coupX","screwX"),("screwX","brgX"),("brgX","p04_X"),
    ("railY","carY"),("railX","carX"),("tank","tank_rim"),("tank","tank_cradle"),
    # new hardware that is designed to mate (bolt in bore, nut on thread, stack of washers on thread)
    ("brg_front","bolt_front"),("nut_front","bolt_front"),("bolthead_front","bolt_front"),
    ("nut_rear","bolt_rear"),("bolthead_rear","bolt_rear"),("p09b","bolt_rear"),
    ("bolt_spool","bolthead_spool"),("bolt_spool","nut_adjust"),("bolt_spool","nut_lock"),("spool_supply","bolt_spool"),
    ("nozzle_power","ring_terminal"),("nozzle_power","washer_m6"),("nozzle_power","nut_m6"),("ring_terminal","washer_m6"),("washer_m6","nut_m6"),
    ("shaft_take","spool_take"),("motor_take","shaft_take"),("p10","shaft_take"),
]}
def mated(a, b):
    if frozenset((a, b)) in MATED: return True
    ka, kb = S[a].kind, S[b].kind
    # a wire lying in a nozzle bore / on a pulley or bearing groove / through ring stack is the design intent
    if "wire" in (ka, kb):
        o = b if ka == "wire" else a; w = a if ka == "wire" else b
        if S[o].kind == "hw" or o in ("p09b",): return True
        if w == "lead_black" and o in ("ring_terminal","washer_m6","nut_m6"): return True
    return False

overlaps = []
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        if mated(a, b): continue
        if not aabb_hit(S[a].bounds, S[b].bounds): continue
        v = (S[a].man ^ S[b].man).volume()
        if v > 0.05: overlaps.append((a, b, round(float(v), 3)))
print("=== STATIC OVERLAPS (>0.05 mm3), nominal c=(165,100) ===")
print(overlaps if overlaps else "ZERO overlaps (0.000 mm3)")
total_overlap = sum(v for _,_,v in overlaps)

# ---------- plumbness ----------
def midx(n): b = S[n].bounds; return 0.5*(b[0][0]+b[1][0])
xs = {n: midx(n) for n in ("nozzle_power","nozzle_guide","brg_front","wire_cut","p09b")}
dx = max(abs(xs[k]-xs["wire_cut"]) for k in xs)
cut = S["wire_cut"].bounds
Hc = cut[1][2]-cut[0][2]
plumb_deg = math.degrees(math.atan2(dx, Hc))
bf = S["brg_front"].bounds
print("\n=== PLUMB ===")
print("X centres:", {k: round(v,4) for k,v in xs.items()})
print(f"cutting wire Y span {cut[0][1]:.3f}..{cut[1][1]:.3f} (mid {0.5*(cut[0][1]+cut[1][1]):.3f}); front bearing front tangent Y={bf[0][1]:.3f}; nozzle axis Y={wf.YW}")
print(f"max lateral X offset = {dx:.4f} mm over {Hc:.1f} mm -> {plumb_deg:.4f} deg")

# ---------- travel sweeps ----------
Y_MOV = {"carY","p05","beam","railX","carX","p03_X","p04_X","p06","brg_leg","p07","motX","shaftX","coupX","screwX","brgX"}
X_MOV = {"carX","p07"}
def sweep_1d(mov, axis, vals, static_exclude=set()):
    static = [n for n in names if n not in mov and n not in static_exclude]
    ok = {}; blockers = {}
    for val in vals:
        dx_ = (val - p["c_x"]) if axis == "x" else 0.0
        dy_ = (val - p["c_y"]) if axis == "y" else 0.0
        hits = []
        for m in mov:
            if m not in S: continue
            bm = S[m].bounds + np.array([dx_, dy_, 0.0]); mm = None
            for s_ in static:
                if mated(m, s_): continue
                if not aabb_hit(bm, S[s_].bounds): continue
                if mm is None: mm = S[m].man.translate([dx_, dy_, 0.0])
                v = (mm ^ S[s_].man).volume()
                if v > 0.05: hits.append((m, s_, round(float(v), 2)))
        ok[float(val)] = not hits
        if hits: blockers[float(val)] = hits
    nom = p["c_x"] if axis == "x" else p["c_y"]
    lo = hi = nom
    if ok.get(nom, False):
        while ok.get(lo-1.0, False): lo -= 1.0
        while ok.get(hi+1.0, False): hi += 1.0
    else: lo = hi = None
    return (lo, hi), blockers

res = {}
y_rng, y_blk = sweep_1d(Y_MOV, "y", np.arange(20.0, 200.0, 1.0), static_exclude={"blank"})
x_rng, x_blk = sweep_1d(X_MOV, "x", np.arange(30.0, 300.0, 1.0), static_exclude={"blank"})
print("\n=== MACHINE TRAVEL (no blank) ===")
print("Y c_y:", y_rng, "lo blk", y_blk.get(y_rng[0]-1, [])[:2], "hi blk", y_blk.get(y_rng[1]+1, [])[:2])
print("X c_x:", x_rng, "lo blk", x_blk.get(x_rng[0]-1, [])[:2], "hi blk", x_blk.get(x_rng[1]+1, [])[:2])
yb_rng, yb_blk = sweep_1d(Y_MOV | {"blank"}, "y", np.arange(20.0, 200.0, 1.0), static_exclude={"wire_cut","wire_supply"})
xb_rng, xb_blk = sweep_1d(X_MOV | {"blank"}, "x", np.arange(30.0, 300.0, 1.0), static_exclude={"wire_cut","wire_supply"})
bw, bd, bt = 80.0, 55.0, 20.0
print(f"\n=== TRAVEL WITH {bw:.0f}x{bd:.0f}x{bt:.0f} mm BLANK (wire_cut excluded = that is the cut) ===")
print("Y c_y:", yb_rng, "hi blk", yb_blk.get(yb_rng[1]+1, [])[:3])
print("X c_x:", xb_rng, "lo blk", xb_blk.get(xb_rng[0]-1, [])[:3], "hi blk", xb_blk.get(xb_rng[1]+1, [])[:3])

# ---------- envelope + min gaps ----------
yw = wf.YW; yret = wf.Y_RET
throat = yret - yw
shelf_z, shelf_top = 56.0, 64.0
print("\n=== ENVELOPE ===")
print(f"throat (cut wire -> return wire, centre to centre) = {throat:.2f} mm (old 180 wrap: 22.00)  gain +{throat-22:.2f} mm ({throat/22:.2f}x)")
print(f"clear material behind cut (return wire radius .16, 1.5 mm margin) = {throat-0.16-1.5:.2f} mm")
print("Y reach in dipper frame: wire at local Y = %.0f .. %.0f (stroke %.0f mm)" % (yw - y_rng[1], yw - y_rng[0], y_rng[1]-y_rng[0]))
print("Z: horizontal wire Z=%.2f, J-arm top Z=27.5, shelf bottom Z=%.1f -> clearance under dipper shelf %.2f ; under blank (Z=64) %.2f" % (wf.Z_WIRE_LOW, shelf_z, shelf_z-27.5, shelf_top-wf.Z_WIRE_LOW))
print("Z: nozzle tip Z=%.1f ; blank on shelf top Z=64 -> max blank thickness (tip clearance 3) = %.1f ; to waterline 90 = %.1f" % (wf.NOZ_TIP_Z, wf.NOZ_TIP_Z-3-64, 90-64))
gaps = {}
for a, b in [("blank","wire_return"),("blank","p09"),("p07","p09"),("p07","wire_return"),("blank","p09b"),("p09","tank"),("p09","tank_rim"),("p08b","plate01_up_L"),("p08b","plate01_up_R"),("spool_supply","plate01_up_L"),("spool_supply","plate01_up_R"),("spool_supply","p08"),("spool_supply","spool_take"),("spool_supply","p10"),("p08b","p10"),("wire_to_take","p09"),("wire_return","p09"),("wire_return","tank_rim"),("wire_return","tank"),("p09","tank_floor") ]:
    if a in S and b in S:
        gaps[(a,b)] = round(float(S[a].man.min_gap(S[b].man, 100.0)), 2)
print("min gaps (mm):", gaps)

# blank-vs-return wire at worst-case Y (c_y max) with X-range
S2, p2 = build(c_y=y_rng[1])
g = S2["blank"].man.min_gap(S2["wire_return"].man, 100.0)
print(f"blank rear edge (world Y={S2['blank'].bounds[1][1]:.1f}) at c_y={y_rng[1]:.0f}: gap to return wire = {g:.2f} mm")

out = dict(nominal_overlaps_mm3=round(total_overlap,3), overlaps=overlaps, plumb_dx_mm=round(dx,4), plumb_deg=round(plumb_deg,4),
           throat_mm=throat, y_travel=y_rng, x_travel=x_rng, y_travel_blank=yb_rng, x_travel_blank=xb_rng, gaps={f"{a}|{b}":v for (a,b),v in gaps.items()})
json.dump(out, open("project files","w"), indent=2, default=float)
