import sys, math, hashlib
import numpy as np, trimesh
sys.path.insert(0, "project files")
import r3_lib as L, build_rev3 as B, scene_rev3 as S

def check_scene(variant):
    sc = S.build(variant=variant)
    items = {k: v for k, v in sc.items() if hasattr(v, "man")}
    bbs = {k: it.man.bounding_box() for k, it in items.items()}
    keys = list(items.keys())
    hits = []
    for i in range(len(keys)):
        a = keys[i]; ba = bbs[a]
        for j in range(i + 1, len(keys)):
            b = keys[j]
            if frozenset((a, b)) in S.MATED: continue
            if items[a].kind == "wire" or items[b].kind == "wire": continue
            bb = bbs[b]
            if ba[3] <= bb[0] + 1e-3 or bb[3] <= ba[0] + 1e-3: continue
            if ba[4] <= bb[1] + 1e-3 or bb[4] <= ba[1] + 1e-3: continue
            if ba[5] <= bb[2] + 1e-3 or bb[5] <= ba[2] + 1e-3: continue
            v = (items[a].man ^ items[b].man).volume()
            if v > 0.05:
                hits.append((a, b, round(v, 3)))
    print(f"Scene [{variant}]: {len(items)} items checked -> {len(hits)} collisions:", hits)
    return sc, hits

sc_plate, h1 = check_scene("plate")
sc_small, h2 = check_scene("small")

p08, p08c, p08d, p09, p10 = sc_plate["p08"].man, sc_plate["p08c"].man, sc_plate["p08d"].man, sc_plate["p09"].man, sc_plate["p10"].man
mot, shp, spt = sc_plate["motor_take"].man, sc_plate["shaft_take"].man, sc_plate["spool_take"].man
parts_chk = dict(p08=p08, p08c=p08c, p08d=p08d, p09=p09, p10=p10, motor=mot, shaft=shp, spool=spt)

fasteners = {}
for i, (xx, zz) in enumerate(B.TK_BOLTS_36G):
    fasteners[f"tk_m3_{i}"] = L.cyl_y(3.0, 287.0, 299.0, xx, zz, 24) + L.cyl_y(5.5, 284.0, 287.0, xx, zz, 24)
for i, dy in enumerate((-14.0, 14.0)):
    for j, dz in enumerate((-11.0, 29.0)):
        yy, zz = L.TK_Y + dy, L.TK_Z + dz
        fasteners[f"m4_bolt_{i}_{j}"] = L.cyl_x(4.0, 134.0, 139.6, yy, zz, 24) + L.cyl_x(7.6, 137.2, 139.6, yy, zz, 24)
        fasteners[f"m4_access_{i}_{j}"] = L.cyl_x(8.0, 139.8, 185.0, yy, zz, 24)
for i, (dx, zz) in enumerate(B.HANGER_ROWS):
    for sgn in (-1, 1):
        xx = L.XC + sgn * dx
        fasteners[f"d_rear_{i}_{sgn}"] = L.cyl_y(3.0, 286.0, 300.0, xx, zz, 24) + L.cyl_y(5.5, 300.0, 303.0, xx, zz, 24)
for i, yy in enumerate(B.NH_Y_36):
    for sgn in (-1, 1):
        xx = L.XC + sgn * 7.0
        fasteners[f"c_nose_{i}_{sgn}"] = L.cyl_z(3.0, 180.0, 194.0, xx, yy, 24) + L.cyl_z(5.5, 177.0, 180.0, xx, yy, 24)
for i, zz in enumerate(B.P09_BOLT_Z):
    fasteners[f"p09_bolt_{i}"] = L.cyl_y(3.0, 284.0, 300.0, L.XC, zz, 24) + L.cyl_y(5.5, 300.0, 303.0, L.XC, zz, 24)

fhits = []
for fn, fm in fasteners.items():
    for pn, pm in parts_chk.items():
        v = (fm ^ pm).volume()
        if v > 0.05:
            fhits.append((fn, pn, round(v, 3)))
print(f"Fastener & M4-access check ({len(fasteners)} items): {len(fhits)} hits:", fhits)

# Also check tank / rim / wire_return clearance to lowered motor & spool
for nm in ("tank", "tank_rim", "tank_cradle", "wire_return"):
    if nm in sc_plate:
        for tn in ("p10", "motor_take", "shaft_take", "spool_take"):
            v = (sc_plate[nm].man ^ sc_plate[tn].man).volume()
            if v > 0.01:
                print(f"  TANK/WIRE HIT: {nm} vs {tn} = {v:.3f}")

R = "project files"
for f in [
    "r3_08_moving_c_frame_carriage_x1.stl",
    "r3_08c_upper_nozzle_holder_x1.stl",
    "r3_08d_upper_arm_x1.stl",
    "r3_09_lower_underpass_arm_x1.stl",
    "r3_10_worm_takeup_bracket_x1.stl",
]:
    md5 = hashlib.md5(open(R + f, "rb").read()).hexdigest()
    tm = trimesh.load(R + f)
    print(f"STL {f}: md5={md5} ext={np.round(tm.extents,2).tolist()} vol={tm.volume/1000:.2f}cm3 tris={len(tm.faces)} wt={tm.is_watertight}")
