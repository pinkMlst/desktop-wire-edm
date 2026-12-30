"""Thin ABS concept prototype of the Rev 3.8q unified enclosure (r3_17a base, r3_17b lid).
Separate prototype: reads the canonical Rev 3.8q solids from enclosure37_unified.build_base/build_lid and never writes them.
World frame as canonical: X right, Y rear, Z up. Interior faces stay fixed; outer faces move inward to leave 0.8 mm.
Print: base back plate on the bed (+Y up), lid outer face on the bed (-Y up).
"""
import sys, os, json, hashlib
sys.path.insert(0, "project files")
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import box, cyl_y, to_tm

OUT = "project files"
T = 0.8                                   # one 0.8 mm extrusion line
BIG = 500.0

# canonical interior faces (fixed)
IX0, IX1, IZ0, IZ1 = E.IX0, E.IX1, E.IZ0, E.IZ1
Y_IN, RIM = E.Y_IN, E.RIM
# prototype outer faces
PX0, PX1 = IX0 - T, IX1 + T               # 62.0 .. 238.0
PZ0, PZ1 = IZ0 - T, IZ1 + T               # 64.0 .. 146.0
PY_BACK = Y_IN - T                        # 342.4
PY_LID = RIM + T                          # 382.2

# bay partitions thinned to 0.8, kept centred
PA_C = sum(E.P_A) / 2; PB_C = sum(E.P_B) / 2

# frame mount reinforcement: local pad on the INSIDE of the back plate (outside stays flat on the frame plane offset)
PAD_T = 2.4                               # 0.8 back plate + 2.4 pad = 3.2, same as the canonical back plate
PAD_X, PAD_Z = 16.0, 10.0                 # slot 9.4 long (X) x 3.4 wide (Z)

def build_proto_base():
    m = E.build_base()
    # 1. thin side walls and back plate by moving the outer faces inward
    m = m ^ box(PX0, PX1, PY_BACK, RIM + 1.0, PZ0, PZ1)
    # 2. remove the 4 lid screw bosses (and their pilot holes), keeping the dividers and outer walls they join
    for (x, z) in E.LID_SCREWS:
        cut = cyl_y(E.LID_BOSS_D + 0.2, Y_IN - 0.001, RIM + 1.0, x, z, 48)
        cut = cut ^ box(IX0, IX1, Y_IN - 0.001, RIM + 1.0, IZ0, IZ1)
        for pa, pb_ in (E.P_A, E.P_B):
            cut -= box(pa, pb_, Y_IN - 0.002, E.PART_TOP, IZ0 - 0.001, IZ1 + 0.001)
        m -= cut
    # 3. partitions 2.4 -> 0.8, centred
    for c in (PA_C, PB_C):
        m -= box(c - 1.3, c - T / 2, Y_IN - 0.001, E.PART_TOP + 0.001, IZ0, IZ1)
        m -= box(c + T / 2, c + 1.3, Y_IN - 0.001, E.PART_TOP + 0.001, IZ0, IZ1)
    # Rev 3.8z: reconnect divider fillets to the 0.8 mm prototype dividers
    thin = [(c - T / 2, c + T / 2) for c in (PA_C, PB_C)]
    oldv, oldb = E.corner_fillets()
    newv, newb = E.corner_fillets(thin=thin)
    for c in (PA_C, PB_C):
        band = box(c - 3.6, c + 3.6, Y_IN, RIM, IZ0, IZ1)
        keep = box(c - T / 2, c + T / 2, Y_IN - .1, RIM + .1, IZ0 - .1, IZ1 + .1)
        m -= ((oldv + oldb) ^ band) - keep
        added = [part for part in ((newv + newb) ^ band).decompose() if part.volume() > .05]
        for part in added:
            m += part
    # 4. inside reinforcement pads around the 4 frame mount slots
    for cx in E.COLC:
        for z in E.MOUNT_Z:
            m += box(cx - PAD_X / 2, cx + PAD_X / 2, Y_IN - 0.01, Y_IN + PAD_T, z - PAD_Z / 2, z + PAD_Z / 2)
    for cx in E.COLC:
        for z in E.MOUNT_Z:
            m -= E.slot_y(3.4, 3.4, E.MOUNT_SLOT_L, PY_BACK - 1, Y_IN + PAD_T + 1, cx, z, "x")
    # 4b. : thinning removes the canonical slot rounds; give the remaining 0.8 mm dividers their own rounded entries
    for name, c in (("A", PA_C), ("B", PB_C)):
        for cut in E.divider_slot_cutters(name, c - T / 2, c + T / 2, radius=0.25):
            m -= cut
    # 5. PWM pot hole stays dia 7.2; the washer recess was outside the new 0.8 top wall and is gone (step 1)
    # Rev 3.8z3: repeat the local Partition A reduction after rebuilding thin-divider fillets
    # Rev 3.8z3: keep a closed 1.2 mm floor under board pilots in the separate thin prototype.
    for group in E.board_holes():
        for (x, z) in group:
            floor_top = PY_BACK + 1.2
            m += cyl_y(E.M3_PILOT_D + 0.2, PY_BACK, floor_top, x, z, 96)
            m -= E.m3_pilot(x, z, E.BD_Y0, E.BD_Y0 - floor_top)
    return E.pwm_divider_cut(m)

LIP_T = 0.8
def build_proto_lid():
    m = E.build_lid()
    # 1. thin lid plate and trim lid outline to the new base outline
    m = m ^ box(PX0, PX1, -BIG, PY_LID, PZ0, PZ1)
    # 2. fill the 4 lid screw holes
    for (x, z) in E.LID_SCREWS:
        m += cyl_y(3.6, RIM - 0.01, PY_LID, x, z, 32)
    # 3. busbar studs: drop the inward dia 12 bosses and the counterbores; plain dia 3.3 holes through the 0.8 lid
    for (_, z) in E.BUS_POSTS:
        m -= cyl_y(E.BUS_BOSS_D + 0.2, E.BUS_BOSS_FACE - 0.5, RIM, E.BUS_X, z, 64)   # flush with the lid inner face, no skin left
        m += cyl_y(E.BUS_CB_D + 0.2, RIM, PY_LID, E.BUS_X, z, 48)
        m -= cyl_y(E.BUS_BORE_D, RIM - 1.0, PY_LID + 1.0, E.BUS_X, z, 32)
    # 4. locating lip 2.0 -> 0.8, outer (locating) faces kept
    lo_x0, lo_x1 = IX0 + 0.3, IX1 - 0.3
    lo_z0, lo_z1 = IZ0 + 0.3, IZ1 - 0.3
    yl0, yl1 = RIM - 2.1, RIM + 0.005
    ring = box(lo_x0 + LIP_T, lo_x1 - LIP_T, yl0, yl1, lo_z0 + LIP_T, lo_z1 - LIP_T) \
         - box(IX0 + 2.3, IX1 - 2.3, yl0 - 0.1, yl1 + 0.1, IZ0 + 2.3, IZ1 - 2.3)
    m -= ring
    # 5. insulating divider 2.4 -> 0.8, centred on Z 103.5
    zc = E.BUS_DIV_Z
    m -= box(E.BUS_DIV_X[0] - 0.1, E.PWM_DIV_END + 0.01, E.BUS_DIV_TIP - 0.1, RIM - 0.001, zc - 1.3, zc - T / 2)
    m -= box(E.BUS_DIV_X[0] - 0.1, E.PWM_DIV_END + 0.01, E.BUS_DIV_TIP - 0.1, RIM - 0.001, zc + T / 2, zc + 1.3)
    # 6. PWM anti-rotation tabs 2.0 -> 0.8, faces toward the board kept (0.4 clearance)
    z0, z1 = E.PWM_TAB_Z
    lx1 = E.PWM_X0 - E.PWM_TAB_CLR; rx0 = E.PWM_X1 + E.PWM_TAB_CLR
    m -= box(lx1 - E.PWM_TAB_T - 0.1, lx1 - T, E.PWM_TAB_Y0 - 0.1, RIM - 0.001, z0 - 0.1, z1 + 0.1)
    z0, z1 = E.PWM_TAB_Z_R
    m -= box(rx0 + T, rx0 + E.PWM_TAB_T + 0.1, E.PWM_TAB_Y0 - 0.1, RIM - 0.001, z0 - 0.1, z1 + 0.1)
    return m

def md5(p): return hashlib.md5(open(p, "rb").read()).hexdigest()

def report(tm, name):
    tm = tm.copy(); tm.merge_vertices()
    parts = tm.split(only_watertight=False)
    b = tm.bounds
    return dict(name=name, watertight=bool(tm.is_watertight), winding=bool(tm.is_winding_consistent), bodies=int(tm.body_count),
                pieces=len(parts), volume_cm3=round(float(tm.volume) / 1000, 3),
                solid_abs_g=round(float(tm.volume) / 1000 * 1.04, 1),
                size=[round(float(v), 2) for v in (b[1] - b[0])], bounds=np.round(b, 2).tolist())

if __name__ == "__main__":
    base = build_proto_base(); lid = build_proto_lid()
    tb = to_tm(base); tl = to_tm(lid)
    # print orientation: base back plate on bed -> rotate so -Y becomes -Z? back face Y=PY_BACK down: rotate +90 about X maps +Y to +Z, so -Y to -Z.
    pb = tb.copy(); pb.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    pl = tl.copy(); pl.apply_transform(trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0]))
    for p in (pb, pl):
        p.apply_translation([0, 0, -p.bounds[0][2]])
    fb = OUT + "prototype_thin_abs_enclosure_base_x1.stl"
    fl = OUT + "prototype_thin_abs_enclosure_lid_x1.stl"
    fbw = OUT + "prototype_thin_abs_enclosure_base_x1_world.stl"
    flw = OUT + "prototype_thin_abs_enclosure_lid_x1_world.stl"
    pb.export(fb); pl.export(fl); tb.export(fbw); tl.export(flw)
    rep = {}
    for key, p in (("base_print", fb), ("lid_print", fl), ("base_world", fbw), ("lid_world", flw)):
        t = trimesh.load(p, force="mesh")
        rep[key] = report(t, os.path.basename(p)); rep[key]["md5"] = md5(p)
        rep[key]["zmin"] = round(float(t.bounds[0][2]), 3)
    tot = rep["base_world"]["volume_cm3"] + rep["lid_world"]["volume_cm3"]
    rep["total_volume_cm3"] = round(tot, 3); rep["total_solid_abs_g"] = round(tot * 1.04, 1)
    cb = trimesh.load("project files", force="mesh")
    cl = trimesh.load("project files", force="mesh")
    rep["canonical_volume_cm3"] = [round(cb.volume / 1000, 3), round(cl.volume / 1000, 3)]
    print(json.dumps(rep, indent=1))
