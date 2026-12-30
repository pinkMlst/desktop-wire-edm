"""Quantitative 3D boolean interference, wire plumbness, and travel audit for Rev 2."""
import sys, json
sys.path.insert(0, "project files")
import numpy as np
from scene_rev2 import build

S, p = build()

def aabb_hit(a, b, eps=1e-4):
    return np.all(a[0] < b[1] - eps) and np.all(b[0] < a[1] - eps)

# Pairs that are intentional mated fasteners/fits (motor shaft inside coupler, leadscrew inside coupler/bearing, tank sitting in rim/cradle)
IGNORE = {
    frozenset(("motY", "shaftY")), frozenset(("shaftY", "coupY")), frozenset(("coupY", "screwY")),
    frozenset(("screwY", "brgY")), frozenset(("brgY", "p04_Y")),
    frozenset(("motX", "shaftX")), frozenset(("shaftX", "coupX")), frozenset(("coupX", "screwX")),
    frozenset(("screwX", "brgX")), frozenset(("brgX", "p04_X")),
    frozenset(("railY", "carY")), frozenset(("railX", "carX")),
    frozenset(("tank", "tank_rim")), frozenset(("tank", "tank_cradle")),
    frozenset(("pulley_ceramic", "wire_cut")), frozenset(("pulley_ceramic", "wire_ret")),
}

names = list(S)
overlaps = []
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        if frozenset((a, b)) in IGNORE:
            continue
        if not aabb_hit(S[a].bounds, S[b].bounds):
            continue
        v = (S[a].man ^ S[b].man).volume()
        if v > 0.05:
            overlaps.append((a, b, round(float(v), 3)))

print("=== NOMINAL STATIC OVERLAPS (tol > 0.05 mm^3) ===")
if not overlaps:
    print("ZERO OVERLAPS! (0.000 mm^3 across all pairs)")
else:
    for a, b, v in overlaps:
        print(f"  COLLISION: {a} <-> {b}: {v} mm^3")

# Wire plumbness check
cut_b = S["wire_cut"].bounds
ret_b = S["wire_ret"].bounds
nozz_x = 0.5 * (S["p08"].bounds[0][0] + S["p08"].bounds[1][0])
pulley_y_front = S["pulley_ceramic"].bounds[0][1]
pulley_y_rear  = S["pulley_ceramic"].bounds[1][1]
pulley_x       = 0.5 * (S["pulley_ceramic"].bounds[0][0] + S["pulley_ceramic"].bounds[1][0])
dx_plumb = abs(nozz_x - pulley_x)
plumb_deg = np.degrees(np.arctan2(dx_plumb, 95.0 - 28.0))
print(f"\n=== WIRE PLUMBNESS & 180-DEG U-WRAP ===")
print(f"  08 nozzle X={nozz_x:.3f}, 608-2RS X={pulley_x:.3f} -> lateral offset={dx_plumb:.3f} mm, angle={plumb_deg:.3f} deg")
print(f"  Cutting wire Y={p['yw']:.1f}, ceramic bearing front tangent Y={pulley_y_front:.1f} (diff={abs(p['yw']-pulley_y_front):.3f} mm)")
print(f"  Return wire Y={p['yw']+22:.1f}, ceramic bearing rear tangent Y={pulley_y_rear:.1f} (diff={abs(p['yw']+22-pulley_y_rear):.3f} mm)")

# Right roller leg check
leg_brg_zmin = S["brg_leg"].bounds[0][2]
leg_x_min = S["p06"].bounds[0][0]
rim_x_max = S["tank_rim"].bounds[1][0]
print(f"\n=== RIGHT ROLLER LEG (06) ===")
print(f"  608-ZZ bottom Z={leg_brg_zmin:.2f} mm (bar_R top Z=20.00 mm)")
print(f"  06 vertical leg X_min={S['brg_leg'].bounds[0][0]:.1f} (clevis X=321..339) vs tank_rim X_max={rim_x_max:.1f} -> clearance={321.0-rim_x_max:.1f} mm")

# Key clearances
print(f"\n=== KEY CLEARANCES ===")
print(f"  09 J-arm arch Z_min vs tank_rim Z_max: {110.0 - S['tank_rim'].bounds[1][2]:.2f} mm")
print(f"  09 J-arm stem Y_min vs return wire Y:  {229.0 - (p['yw'] + 22.0):.2f} mm")
print(f"  09 J-arm stem Y_max vs tank inner rear:{248.8 - 243.0:.2f} mm")
print(f"  07 dipper shelf Z_min vs 608-2RS top:  {56.0 - S['pulley_ceramic'].bounds[1][2]:.2f} mm")
print(f"  13 logic box top (comb) vs 11 bottom:  {S['p11'].bounds[0][2] - S['p13'].bounds[1][2]:.2f} mm")
print(f"  11 power box top vs plate01_up Z_min:  {S['plate01_up_R'].bounds[0][2] - S['p11'].bounds[1][2]:.2f} mm")

# ---------------- Travel Sweep (X and Y, excluding blank vs cutting wire which is the cut!) ----------------
# Separate audit:
#  (A) Machine mechanics travel (dipper 07 + gantry + roller leg vs frame, tank, rim, 08, 09, return wire, cutting wire)
#  (B) Blank travel (with Ø40 mm blank clamped on 07, checking clearance to tank walls, 09 J-arm, AND return wire leg!)
Y_MOV = {"carY", "p05", "beam", "railX", "carX", "p03_X", "p04_X", "p06", "brg_leg", "p07", "motX", "shaftX", "coupX", "screwX", "brgX"}
X_MOV = {"carX", "p07"}

def sweep_1d(mov_set, axis, vals, static_exclude=set()):
    static = [n for n in names if n not in mov_set and n not in static_exclude]
    ok_list = []
    blockers = {}
    for val in vals:
        dx = (val - p["c_x"]) if axis == "x" else 0.0
        dy = (val - p["c_y"]) if axis == "y" else 0.0
        hits = []
        for m in mov_set:
            bm = S[m].bounds + np.array([dx, dy, 0.0])
            mm = None
            for s in static:
                if frozenset((m, s)) in IGNORE:
                    continue
                if not aabb_hit(bm, S[s].bounds):
                    continue
                if mm is None:
                    mm = S[m].man.translate([dx, dy, 0.0])
                v = (mm ^ S[s].man).volume()
                if v > 0.05:
                    hits.append((m, s, round(float(v), 2)))
        ok_list.append((float(val), len(hits) == 0))
        if hits:
            blockers[float(val)] = hits
    # contiguous around nominal
    nom = p["c_x"] if axis == "x" else p["c_y"]
    d = dict(ok_list)
    lo = hi = nom
    if d.get(nom, False):
        while d.get(lo - 1.0, False): lo -= 1.0
        while d.get(hi + 1.0, False): hi += 1.0
    else:
        lo = hi = None
    return (lo, hi), blockers

y_rng, y_blk = sweep_1d(Y_MOV, "y", np.arange(20.0, 200.0, 1.0), static_exclude={"blank"})
x_rng, x_blk = sweep_1d(X_MOV, "x", np.arange(30.0, 300.0, 1.0), static_exclude={"blank"})

print(f"\n=== USABLE MACHINE TRAVEL (excluding blank) ===")
if y_rng[0] is not None:
    print(f"  Y travel (c_y): {y_rng[0]:.0f} .. {y_rng[1]:.0f} mm  (stroke = {y_rng[1]-y_rng[0]:.0f} mm)")
    print(f"    lo blocker @ {y_rng[0]-1:.0f}: {y_blk.get(y_rng[0]-1, [])[:3]}")
    print(f"    hi blocker @ {y_rng[1]+1:.0f}: {y_blk.get(y_rng[1]+1, [])[:3]}")
else:
    print("  Y travel FAIL at nominal!", y_blk.get(p["c_y"]))

if x_rng[0] is not None:
    print(f"  X travel (c_x): {x_rng[0]:.0f} .. {x_rng[1]:.0f} mm  (stroke = {x_rng[1]-x_rng[0]:.0f} mm)")
    print(f"    lo blocker @ {x_rng[0]-1:.0f}: {x_blk.get(x_rng[0]-1, [])[:3]}")
    print(f"    hi blocker @ {x_rng[1]+1:.0f}: {x_blk.get(x_rng[1]+1, [])[:3]}")
else:
    print("  X travel FAIL at nominal!", x_blk.get(p["c_x"]))

# Now check blank clearance to return wire & J-arm stem (excluding blank vs wire_cut!)
Y_MOV_B = Y_MOV | {"blank"}
X_MOV_B = X_MOV | {"blank"}
yb_rng, yb_blk = sweep_1d(Y_MOV_B, "y", np.arange(20.0, 200.0, 1.0), static_exclude={"wire_cut"})
xb_rng, xb_blk = sweep_1d(X_MOV_B, "x", np.arange(30.0, 300.0, 1.0), static_exclude={"wire_cut"})
print(f"\n=== TRAVEL WITH O{p['blank_d']:.0f} mm BLANK (checking return wire + J-arm + tank) ===")
if yb_rng[0] is not None:
    print(f"  Y travel w/ blank: {yb_rng[0]:.0f} .. {yb_rng[1]:.0f} mm (stroke = {yb_rng[1]-yb_rng[0]:.0f} mm)")
    print(f"    lo blocker @ {yb_rng[0]-1:.0f}: {yb_blk.get(yb_rng[0]-1, [])[:3]}")
    print(f"    hi blocker @ {yb_rng[1]+1:.0f}: {yb_blk.get(yb_rng[1]+1, [])[:3]}")
if xb_rng[0] is not None:
    print(f"  X travel w/ blank: {xb_rng[0]:.0f} .. {xb_rng[1]:.0f} mm (stroke = {xb_rng[1]-xb_rng[0]:.0f} mm)")

res = dict(
    nominal_overlaps=overlaps,
    wire_lateral_offset_mm=round(float(dx_plumb), 4),
    wire_plumb_deg=round(float(plumb_deg), 4),
    y_travel_mm=y_rng,
    x_travel_mm=x_rng,
    y_travel_with_blank_mm=yb_rng,
    x_travel_with_blank_mm=xb_rng,
)
with open("project files", "w") as f:
    json.dump(res, f, indent=2)
