"""Rev 3 full assembly (nominal pose) with motion groups. grp: '' static, 'x' wire C-frame (moves in X), 'y' table group (moves in Y)."""
import sys, math, json
sys.path.insert(0, "project files"); sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev2 as sr
from r3_lib import *
import build_rev3 as B

COL = dict(bar="#aab4be", plate="#1f77b4", print_="#e8590c", rail="#495057", carr="#2f9e44", motor="#212529", hw="#868e96",
           tank="#74c0fc", box_p="#c86b28", box_l="#2b6cb0", wire="#f59f00", wire_ret="#e03131", blank="#adb5bd", rim="#9775fa",
           table="#f08c00", cframe="#e8590c", yfeed="#d9480f", post="#1971c2")

class Item:
    def __init__(self, name, man, kind, color, grp, label=None, group_ui=None, stl=None):
        self.name, self.man, self.kind, self.color, self.grp = name, man, kind, color, grp
        self.label = label or name; self.ui = group_ui or "Frame"; self.stl = stl
        bb = man.bounding_box(); self.bb = np.array([bb[:3], bb[3:]], float)

def tangent_pt(P, C, R, s):
    px, py = P[0]-C[0], P[1]-C[1]; d = math.hypot(px, py); a = math.acos(R / d)
    th = math.atan2(py, px) + s * a
    return (C[0] + R*math.cos(th), C[1] + R*math.sin(th))
def seg(p0, p1, d=0.8, x=XC):
    return from_tm(trimesh.creation.cylinder(radius=d/2, segment=[[x, p0[0], p0[1]], [x, p1[0], p1[1]]], sections=16))

def seg3(p0, p1, d=0.8):
    return from_tm(trimesh.creation.cylinder(radius=d/2, segment=[list(map(float, p0)), list(map(float, p1))], sections=16))
def poly3(pts, d=0.8):
    m = None
    for a, b in zip(pts[:-1], pts[1:]):
        s_ = seg3(a, b, d); m = s_ if m is None else m + s_
    return m
def arc_pts(c, R, a0, a1, f, n=10):
    return [f(c[0] + R*math.cos(math.radians(a)), c[1] + R*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
P_TOP_Z = G_LEDGE_Z + HEX_H + TH
def wire_polys(xw, r=None, u=0.0):
    """supply wire: carriage spool (axle on the X carriage, so no stationary leg and no stretching span) -> straight run to F3 -> wrap -> plumb drop.
    r = current spool layer radius (default mid fill), u = axial position of the wire on the spool (+-16 mm)"""
    r = SPOOL["r_mid"] if r is None else r
    b, Ps, Pf = wire_geom(r)
    wrap = arc_pts((F3_Y, F3_Z), F_R, 90 + math.degrees(b), 180, lambda a_, b_: (xw, a_, b_), 8)
    #  (Rev 3.8u): F3 front -> internal tangent to the rear of F4 -> wrap on the rear of F4 -> tangent to the nozzle top.
    g = f4_wire_ld137()
    a_leave = math.degrees(math.atan2(g['p1'][1] - F3_Z, g['p1'][0] - F3_Y)) % 360.0
    wrap = arc_pts((F3_Y, F3_Z), F_R, 90 + math.degrees(b), a_leave, lambda a_, b_: (xw, a_, b_), 8)
    a_in, a_out = g['a_in'], g['a_out']
    sweep = (a_in - a_out) % 360.0
    arc4 = arc_pts((B.F4_Y_LD137, B.F4_Z_LD137), F_R, a_in, a_in + ((a_out - a_in + 180.0) % 360.0 - 180.0), lambda a_, b_: (xw, a_, b_), 8)
    carr = [(xw + u, Ps[0], Ps[1])] + wrap + [(xw, g['p2'][0], g['p2'][1])] + arc4 + [(xw, g['pd'][0], g['pd'][1]), (xw, YW, NOZ_TOP_Z_LD137)]
    return [], [], carr

NOZ_TOP_Z_LD137 = LEDGE_Z + HEX_H + TH   # 107.5, top of the MK8 thread
def f4_wire_ld137():
    """ wire path geometry in the (Y, Z) plane, wire centre on the pulley radius F_R."""
    C1 = np.array([F3_Y, F3_Z]); C2 = np.array([B.F4_Y_LD137, B.F4_Z_LD137]); R = F_R
    Tn = np.array([YW, NOZ_TOP_Z_LD137])
    d = C2 - C1; D = np.linalg.norm(d); u = d / D; perp = np.array([-u[1], u[0]])
    k = (2.0 * R) / D
    best = None
    for s_ in (+1, -1):
        n = k * u + s_ * math.sqrt(1 - k * k) * perp
        for sg in (+1, -1):
            p1 = C1 + sg * R * n; p2 = C2 - sg * R * n
            if abs(np.dot(p2 - p1, n)) < 1e-6 and p1[0] < C1[0] and p2[0] > C2[0]:
                best = (p1, p2)
    p1, p2 = best
    dd = C2 - Tn; Dn = np.linalg.norm(dd); un = dd / Dn; a = math.acos(R / Dn)
    deps = []
    for s_ in (+1, -1):
        th = math.atan2(un[1], un[0]) + s_ * a
        deps.append(C2 + R * np.array([math.cos(th), math.sin(th)]))
    pd = [p for p in deps if p[0] > C2[0]][0]
    pol = lambda p: math.degrees(math.atan2(p[1] - C2[1], p[0] - C2[0])) % 360.0
    return dict(p1=p1, p2=p2, pd=pd, a_in=pol(p2), a_out=pol(pd))

def tank_items(orient="ccw"):
    """acrylic tank (portrait), the print coordinator top rim and bottom cradle rotated +-90 deg about the tank centre"""
    import scene_rev2 as srr
    zb = srr.BENCH + 2.4; H = 103.0; zt = zb + H
    def rect_pts(wx, wy, z):
        return [[sx * wx / 2, sy * wy / 2, z] for sx in (-1, 1) for sy in (-1, 1)]
    t = 3.175
    outer = trimesh.convex.convex_hull(np.array(rect_pts(201.6, 250.8, zb) + rect_pts(200.03, 252.41, zt)))
    inner = trimesh.convex.convex_hull(np.array(rect_pts(201.6 - 2*t, 250.8 - 2*t, zb + t) + rect_pts(200.03 - 2*t, 252.41 - 2*t, zt + 1)))
    shell = (from_tm(outer) - from_tm(inner)).translate([TX, TY, 0])
    ang = 90.0 if orient == "ccw" else -90.0
    Rm = srr.Rz(ang)
    rim = srr.load_stl(srr.RIMS + "edm_tank_top_rim_v4_notruss_sloppy_installed_orientation.stl")
    rim = srr.place(rim, Rm, (TX, TY, zt))
    cr = srr.load_stl(srr.RIMS + "edm_tank_bottom_cradle.stl")
    cr = srr.place(cr, Rm, (TX, TY, srr.BENCH))
    return dict(tank=(shell, "#74c0fc", "Acrylic tank 200x252.4x103 (portrait)"), tank_rim=(from_tm(rim), COL["rim"], "the print coordinator top rim (rotated %+d deg)" % ang),
                tank_cradle=(from_tm(cr), COL["rim"], "the print coordinator bottom cradle (rotated %+d deg)" % ang))

def build(variant="plate", orient="ccw"):
    S = {}
    def add(name, man, kind, color, grp, label=None, ui=None, stl=None):
        S[name] = Item(name, man, kind, color, grp, label, ui, stl)
    cy = B.CY0
    # ---------------- base frame ----------------
    for n, b in dict(bar_L=(0,20,20,320), bar_R=(280,300,20,320), bar_F=(0,300,0,20), bar_Rr=(0,300,320,340)).items():
        add(n, box(b[0], b[1], b[2], b[3], 0, 20), "bar", COL["bar"], "", "2020 " + n[4:] + " 300 (uncut)", "Frame")
    for nm, (rot, tx, ty) in dict(FL=(0, 0, 0), FR=(90, FR_X, 0), RR=(180, FR_X, FR_Y), RL=(270, 0, FR_Y)).items():
        tmq = sr.place(sr.load_stl(sr.STL_R1 + "01_2020_corner_plate_x8.stl"), sr.Rz(rot), (tx, ty, -5.0))
        add("plate01_" + nm, from_tm(tmq), "plate", COL["plate"], "", "01 corner plate " + nm, "Frame", "01")
    # ---------------- tank: Rev 2 tank, rim and cradle rotated 90 deg (portrait) ----------------
    S["_meta_tank"] = tank_items(orient)
    for n, (man, colr, lab) in S["_meta_tank"].items():
        add(n, man, "tank", colr, "", lab, "Tank & Water")
    # ---------------- Y axis (left) ----------------
    xL = 10.0
    add("railY", box(xL-6, xL+6, 20, 320, 20, 28), "rail", COL["rail"], "", "MGN12H rail 300 uncut (Y)", "Frame")
    add("carY", box(xL-13.5, xL+13.5, cy-22.7, cy+22.7, 23, 33), "carr", COL["carr"], "y", "MGN12H block (Y)", "Dual-Supported Y 3-Sided U-Table + Clamps")
    m03 = sr.unprint("03_nema17_end_mount_x2.stl", [[0,1,0],[0,0,1],[1,0,0]], [0,0,12])
    m04 = sr.unprint("04_608zz_end_block_x2.stl", [[0,-1,0],[0,0,1],[-1,0,0]], [0,0,313])
    import motor_mounts33 as MM
    add("p03_Y", MM.build_03y(), "print", COL["print_"], "", "r3_03y Y motor L-corner bracket (bar_L + bar_F, 4 x M3)", "Frame", "r3_03y")
    def m3(axis, a, b, c0, c1):
        f = {"x": cyl_x, "y": cyl_y, "z": cyl_z}[axis]
        return f(3.0, c0, c1, a, b, 16)
    def m3h(axis, a, b, c0, c1):
        f = {"x": cyl_x, "y": cyl_y, "z": cyl_z}[axis]
        return f(5.5, c0, c1, a, b, 24)
    hwY = None
    for (y, z) in MM.Y_LEGA_BOLTS: hwY = (m3("x", y, z, -8.0, 6.0) + m3h("x", y, z, -11.0, -8.0)) if hwY is None else hwY + m3("x", y, z, -8.0, 6.0) + m3h("x", y, z, -11.0, -8.0)
    for (x, z) in MM.Y_FOOT_BOLTS: hwY = hwY + m3("y", x, z, -8.0, 6.0) + m3h("y", x, z, -11.0, -8.0)
    add("bolts_03y", hwY, "hw", COL["hw"], "", "M3 x 14 bolts (4): 2 into the bar_L left T-slot, 2 into the bar_F front T-slot", "Frame")
    tn = None
    for (y, z) in MM.Y_LEGA_BOLTS: t = box(1.0, 4.4, y - 5.0, y + 5.0, z - 3.0, z + 3.0); tn = t if tn is None else tn + t
    for (x, z) in MM.Y_FOOT_BOLTS: tn = tn + box(x - 5.0, x + 5.0, 1.0, 4.4, z - 3.0, z + 3.0)
    add("tnuts_03y", tn, "hw", "#adb5bd", "", "M3 sliding T-nuts (4) for the Y mount", "Frame")
    add("p04_Y", B.build_04y(), "print", COL["print_"], "", "r3_04y Y rear end block (trimmed 04)", "Frame", "r3_04y")
    add("motY", box(xL-21.15, xL+21.15, -12 - MOT_Y_LEN, -12, SHAFT_Z-21.15, SHAFT_Z+21.15), "motor", COL["motor"], "", "NEMA17 48 mm body (Y)", "Frame")
    add("shaftY", cyl_y(5, -12, 12, xL, SHAFT_Z), "hw", COL["hw"], "", "shaft (Y)", "Frame")
    add("coupY", cyl_y(19, -2, 23, xL, SHAFT_Z), "hw", COL["hw"], "", "5-8 coupler (Y)", "Frame")
    add("screwY", cyl_y(8, 13, 313, xL, SHAFT_Z), "hw", COL["hw"], "", "Tr8x2 300 (Y)", "Frame")
    add("brgY", tube_y(22, 8, 302.5, 309.5, xL, SHAFT_Z), "hw", COL["hw"], "", "608ZZ (Y)", "Frame")
    # ---------------- X beam (fixed bridge) on 2 posts ----------------
    add("beam", box(BX0, BX1, YB-10, YB+10, ZB0, ZB1), "bar", COL["bar"], "", "2020 X beam 300 (fixed bridge)", "Frame")
    add("railX", box(BX0, BX1, YB-6, YB+6, ZB1, ZB1+8), "rail", COL["rail"], "", "MGN12H rail 300 uncut (X)", "Frame")
    add("carX", box(XC-22.7, XC+22.7, YB-13.5, YB+13.5, ZB1+3, ZB1+13), "carr", COL["carr"], "x", "MGN12H block (X)", "Moving-X Wire C-Frame")
    add("p03_X", MM.build_03x(), "print", COL["print_"], "", "r3_03x X motor L-saddle (beam rear + bottom faces, 4 x M3)", "Frame", "r3_03x")
    hwX = None
    for (x, z) in MM.X_REAR_BOLTS: s_ = m3("y", x, z, 333.0, 345.0) + m3h("y", x, z, 345.0, 348.0); hwX = s_ if hwX is None else hwX + s_
    for (x, y) in MM.X_BOT_BOLTS: hwX = hwX + m3("z", x, y, 123.0, 135.0) + m3h("z", x, y, 120.0, 123.0)
    add("bolts_03x", hwX, "hw", COL["hw"], "", "M3 x 12 bolts (4): 2 into the beam rear T-slot, 2 into the bottom T-slot", "Frame")
    tx = None
    for (x, z) in MM.X_REAR_BOLTS: t = box(x - 5.0, x + 5.0, 335.6, 339.0, z - 3.0, z + 3.0); tx = t if tx is None else tx + t
    for (x, y) in MM.X_BOT_BOLTS: tx = tx + box(x - 5.0, x + 5.0, y - 3.0, y + 3.0, 129.0, 132.4)
    add("tnuts_03x", tx, "hw", "#adb5bd", "", "M3 sliding T-nuts (4) for the X mount", "Frame")
    add("p04_X", from_tm(sr.place(m04, None, (BX0, YB, ZB0))), "print", COL["print_"], "", "04 608ZZ block (X)", "Frame", "04")
    zs = ZB1 + 25.0
    add("motX", box(BX0-12-MOT_X_LEN, BX0-12, YB-21.15, YB+21.15, zs-21.15, zs+21.15), "motor", COL["motor"], "", "NEMA17 34 mm body (X)", "Frame")
    add("shaftX", cyl_x(5, BX0-12, BX0+12, YB, zs), "hw", COL["hw"], "", "shaft (X)", "Frame")
    add("coupX", cyl_x(19, BX0-2, BX0+23, YB, zs), "hw", COL["hw"], "", "5-8 coupler (X)", "Frame")
    add("screwX", cyl_x(8, BX0+13, BX0+313, YB, zs), "hw", COL["hw"], "", "Tr8x2 300 (X)", "Frame")
    add("brgX", tube_x(22, 8, BX0+302.5, BX0+309.5, YB, zs), "hw", COL["hw"], "", "608ZZ (X)", "Frame")
    COLS_37 = {"L": 85.0, "R": 215.0}   # : the designer's measured rear column spacing, col_L X 75..95, col_R X 205..225 (110 mm gap, 75 mm from edges)
    for sd, cx_ in COLS_37.items():
        add("col_" + sd, box(cx_ - 10, cx_ + 10, YB - 10, YB + 10, COL_Z0, COL_Z1), "bar", COL["bar"], "", "2020 column %s (cut 108.0 mm)" % sd, "Frame")
    T02 = sr.load_stl(sr.STL_R1 + "02_2020_t_plate_x6.stl")
    def tplate(cx_, top):
        tq = T02.copy(); Mx = np.eye(4)
        Mx[:3, :] = [[0, 1, 0, cx_ - 30], [0, 0, -1, YB - 10], [-1, 0, 0, 148.0]] if top else [[0, -1, 0, cx_ + 30], [0, 0, -1, YB - 10], [1, 0, 0, 0.0]]
        tq.apply_transform(Mx); return from_tm(tq)
    for sd, cx_ in COLS_37.items():
        add("tpl_top_" + sd, tplate(cx_, True), "plate", COL["plate"], "", "02 T plate, front, column-to-beam (%s)" % sd, "Frame", "02")
        add("tpl_bot_" + sd, tplate(cx_, False), "plate", COL["plate"], "", "02 T plate, front, column-to-base (%s)" % sd, "Frame", "02")
    # ---------------- electronics (Rev 2 boxes 11-14 on stand-off strips behind the beam) ----------------
    import rev33_parts as R33
    def tplate_rear(cx_, top):
        tq = T02.copy(); Mx = np.eye(4)
        Mx[:3, :] = [[0, 1, 0, cx_ - 30], [0, 0, 1, YB + 10], [-1, 0, 0, 148.0]] if top else [[0, -1, 0, cx_ + 30], [0, 0, 1, YB + 10], [1, 0, 0, 0.0]]
        tq.apply_transform(Mx)
        if np.linalg.det(Mx[:3, :3]) < 0: tq.invert()
        return from_tm(tq)
    for sd, cx_ in COLS_37.items():
        add("tplr_bot_" + sd, tplate_rear(cx_, False), "plate", COL["plate"], "", "02 T plate, REAR, column-to-base (%s)" % sd, "Frame", "02")   # Rev 3.3b: the rear column-to-beam joints are locked by the box bases (6 T plates in total)
    EL = "Electronics Boxes"
    # ---------------- Rev 3.1 benchtop: DROK PSU, Uno + CNC shield tray (all stationary) ----------------
    P_ = PSU
    add("psu_body", box(P_["x0"], P_["x1"], P_["y0"], P_["y1"] - 2, P_["z0"], P_["z1"]), "elec", "#adb5bd", "", "DROK 0-60 V 8 A bench PSU 215x115x50 (metal cage)", EL)
    add("psu_panel", box(P_["x0"], P_["x1"], P_["y1"] - 2, P_["y1"], P_["z0"], P_["z1"]), "elec", "#343a40", "", "DROK front panel (faces rear, +Y)", EL)
    add("psu_display", box(P_["x0"] + 20, P_["x0"] + 80, P_["y1"], P_["y1"] + 0.8, 20, 38), "elec", "#7a1f1f", "", "DROK display", EL)
    add("psu_knobs", cyl_y(22, P_["y1"], P_["y1"] + 13, 165.0, 22) + cyl_y(22, P_["y1"], P_["y1"] + 13, 195.0, 22), "elec", "#212529", "", "DROK V / I knobs", EL)
    add("psu_post_pos", cyl_y(13, P_["y1"], P_["y1"] + 14, 232.0, 24) + cyl_y(15, P_["y1"] + 9, P_["y1"] + 14, 232.0, 24), "elec", "#e03131", "", "DROK output + terminal", EL)
    add("psu_post_neg", cyl_y(13, P_["y1"], P_["y1"] + 14, 250.0, 24) + cyl_y(15, P_["y1"] + 9, P_["y1"] + 14, 250.0, 24), "elec", "#212529", "", "DROK output - terminal", EL)
    add("psu_switch", box(P_["x0"] - 4, P_["x0"], 395, 421, 20, 32) + box(P_["x0"] - 6, P_["x0"] - 4, 402, 410, 23, 29), "elec", "#c92a2a", "", "DROK 110/220 V side switch", EL)
    # : unified 3-board vertical enclosure r3_17a / r3_17b on the rear faces of both columns (replaces r3_11..r3_14 and r3_15a/b)
    import enclosure37_unified as EU
    import importlib.util as _ilu
    _spec = _ilu.spec_from_file_location("boards37", "project files")
    _bd = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_bd)
    add("r3_17a", EU.build_base(), "print", "#e8914f", "", "r3_17a unified 3-board enclosure base (Logic -X, Power middle, Uno + CNC Shield +X, USB-B up)", EL, "r3_17a")
    add("r3_17b", EU.build_lid(), "print", "#f3c08e", "", "r3_17b unified enclosure vented lid with internal +12V / GND stud busbar on the Logic side, studs moved to X 74, divider shortened, two anti-rotation tabs for the internal PWM controller (Rev 3.8q)", EL, "r3_17b")
    _seen = {}
    for _k, _items in _bd.all_boards().items():
        for _n, _m, _c in _items:
            _seen[_n] = _seen.get(_n, 0) + 1
            _nm = _n if _seen[_n] == 1 else "%s_%d" % (_n, _seen[_n])
            add("u_" + _nm, from_tm(_m), "elec", _c, "", "unified enclosure: " + _n.replace("_", " "), EL)
    # 4 x M3 column mount bolts through the back-plate slots into slide-in T-nuts in the column rear T-slots
    _bl = None; _tt = None
    for _cx in EU.COLC:
        for _z in EU.MOUNT_Z:
            _b = cyl_y(3.0, 336.0, 343.2, _cx, _z, 16) + cyl_y(5.5, 343.2, 346.2, _cx, _z, 24)
            _t = box(_cx - 3.0, _cx + 3.0, 335.6, 339.0, _z - 5.0, _z + 5.0)
            _bl = _b if _bl is None else _bl + _b
            _tt = _t if _tt is None else _tt + _t
    add("bolts_r3_17", _bl, "hw", COL["hw"], "", "M3 bolts (4) mounting r3_17a to the column rear T-slots", EL)
    add("tnuts_r3_17", _tt, "hw", "#adb5bd", "", "M3 sliding T-nuts (4) for r3_17a in the column rear T-slots", EL)
    # : internal 12 V stud busbar hardware on the Logic side of the r3_17b lid (M3x10 studs, 4 ring lugs + nut per post)
    for _bn, (_bm, _bc, _blab) in EU.busbar_hardware(10.0, 4).items():
        add(_bn, _bm, "hw", _bc, "", _blab, EL)
    # Rev 3.8q ( fix): PWM controller wholly inside the Logic bay, partition A intact, pot 8 mm from the +X board edge; Rev 3.8p ( inside): PWM controller inside the Logic bay, pot shaft up through the top wall; external r3_17c housing removed
    for _pn, (_pm, _pc, _plab) in EU.pwm_hardware().items():
        add(_pn, _pm, "hw", _pc, "", _plab, EL)
    # ---------------- table group (moves in Y) ----------------
    G = "Dual-Supported Y 3-Sided U-Table + Clamps"
    add("p05", B.build_05(), "print", COL["yfeed"], "y", "r3_05 left riser + bridge", G, "r3_05")
    add("p05b", B.build_05b(), "print", COL["yfeed"], "y", "r3_05b Y nut tower (moved forward 19 mm, foot holes on the front MGN12H bolts)", G, "r3_05b")
    # Rev 3.3f: 3-piece brass Tr8x2 spring-loaded anti-backlash nut, hanging in open air in front of the tower wall (wall front face Y = cy-22)
    yf = cy - 22.0
    add("nutY_flange", tube_y(22, 8.4, yf - 3.5, yf, xL, SHAFT_Z), "hw", "#d9a441", "y", "brass Tr8x2 nut flange 22 mm (Y)", G)
    add("nutY_body", tube_y(12.0, 8.4, yf - 14.0, yf - 3.5, xL, SHAFT_Z), "hw", "#c8963a", "y", "brass Tr8x2 main barrel (Y)", G)
    add("nutY_spring", tube_y(14.0, 10.6, yf - 20.0, yf - 14.0, xL, SHAFT_Z), "hw", "#adb5bd", "y", "compression spring 14 mm OD (Y)", G)
    add("nutY_preload", tube_y(15.0, 8.4, yf - 25.0, yf - 20.0, xL, SHAFT_Z), "hw", "#b8862f", "y", "brass preload nut 15 mm OD (Y)", G)
    for i_, (bx_, bz_) in enumerate(((10.0, 53.0), (2.0, 45.0), (18.0, 45.0))):
        add("nboltY%d" % i_, cyl_y(3.0, cy - 19.0, cy - 16.0, bx_, bz_) + cyl_y(5.5, cy - 16.0, cy - 13.0, bx_, bz_), "hw", COL["hw"], "y", "M3x10 flange bolt from behind (Y)", G)
    add("p06", B.build_06(), "print", COL["yfeed"], "y", "r3_06 right roller yoke + riser + bridge", G, "r3_06")
    for i, dy in enumerate((-20.0, 20.0)):
        o = B.XR - 330.0
        add(f"rollR{i}", tube_x(22, 8, 286.465, 293.535, cy+dy, B.AX_Z_06), "hw", COL["hw"], "y", "608ZZ roller 7.07 wide on bar_L, centered over the V-slot (final X 6.465..13.535, centre X 10.0), seated 1.12 mm into the V-groove, axle Z 29.88", G)
        add(f"rboltR{i}", cyl_x(8, 307.5+o, 353.7+o, cy+dy, B.AX_Z_06), "hw", COL["hw"], "y", "M8x46 roller bolt", G)
        add(f"rboltHR{i}", cyl_x(13, 307.5+o, 312.8+o, cy+dy, B.AX_Z_06, 6), "hw", COL["hw"], "y", "bolt head", G)
        add(f"rnutR{i}", tube_x(14.4, 8, 347.2+o, 353.7+o, cy+dy, B.AX_Z_06, 6), "hw", COL["hw"], "y", "M8 nut", G)
        # : centered inner-race spacers r3_06d 7.05 + 7.05 (was  uneven r3_06c 12.53 inboard + r3_06b 1.60 outboard).
        # Stack 7.05 + 7.07 + 7.05 = 21.17 in the 21.20 clevis gap (0.03 running clearance, 0.015 each side); bearing final X 6.465..13.535.
        add(f"rspcI{i}", tube_x(11.6, 8.4, 279.415, 286.465, cy+dy, B.AX_Z_06), "hw", "#f4a261", "y", "r3_06d centered spacer 7.05 mm (inboard, inner race only)", G)
        add(f"rspcO{i}", tube_x(11.6, 8.4, 293.535, 300.585, cy+dy, B.AX_Z_06), "hw", "#f4a261", "y", "r3_06d centered spacer 7.05 mm (outboard, inner race only)", G)
    add("utable", B.build_07(), "print", COL["table"], "y", "r3_07 stationary U table (3 sides)", G, "r3_07")
    yt = YT_NOM
    if variant == "plate":
        t = 20.0
        for i, xc in enumerate(CL_XC):
            add(f"clamp{i}", B.build_07b().translate([xc, yt - 0.5, 41.0 + t]), "print", COL["table"], "y", "r3_07b strap clamp", G, "r3_07b")
            fy = yt + B.FRONT_SLOT_YC          # Rev 3.6d: front 2020 T-slot centre moved to yt+8.6
            add(f"cscrew{i}", cyl_z(3, 37.6, 67 + 0.0, xc, fy) + cyl_z(6, 67, 69, xc, fy), "hw", COL["hw"], "y", "M3 clamp screw", G)
            add(f"cnut{i}", (box(xc - 5.0, xc + 5.0, fy - 5.0, fy + 5.0, 34.9, 37.4) + box(xc - 3.0, xc + 3.0, fy - 3.0, fy + 3.0, 37.4, 39.7)) - cyl_z(2.5, 34, 40, xc, fy), "hw", COL["hw"], "y", "2020 M3 slide-in T-nut (10 x 10 base on channel floor Z 34.8, 6 mm neck)", G)
            add(f"cjack{i}", cyl_z(3, 41.0, 41.0 + t + 3.0, xc, yt + 1.0), "hw", COL["hw"], "y", "M3 jack screw", G)
        add("blank", box(BL_X0, BL_X1, yt + PART_EDGE, yt + PART_EDGE + D_CUT, 41, 41 + t), "blank", COL["blank"], "y", "steel blank %.1fx%.1fx20" % (BL_X1-BL_X0, D_CUT), "Workpiece")
        pass
    else:
        cb_y = yt + 24.0                      # crossbar M3 holes (local Y 10) land at yt+34, inside the side T-slots (yt+22..46)
        add("crossbar", B.build_07c().translate([0, cb_y, 41.0]), "print", COL["table"], "y", "r3_07c small-part crossbar (bolts across both side Y-slots)", G, "r3_07c")
        for i, xx in enumerate(B.SIDE_SLOT_X):
            add(f"cbscrew{i}", cyl_z(3, 37.6, 46.0, xx, cb_y + 10.0) + cyl_z(6, 46.0, 49.0, xx, cb_y + 10.0), "hw", COL["hw"], "y", "M3x14 crossbar screw (head recessed)", G)
            add(f"cbnut{i}", (box(xx - 5.0, xx + 5.0, cb_y + 5.0, cb_y + 15.0, 34.9, 37.4) + box(xx - 3.0, xx + 3.0, cb_y + 7.0, cb_y + 13.0, 37.4, 39.7)) - cyl_z(2.5, 34, 40, xx, cb_y + 10.0), "hw", COL["hw"], "y", "2020 M3 slide-in T-nut (side slot)", G)
        add("blank", box(XC - 30, XC + 30, cb_y + 14, cb_y + 54, 49, 64), "blank", COL["blank"], "y", "small blank 60x40x15", "Workpiece")
    # ---------------- moving C-frame (X group) ----------------
    G = "Moving-X Wire C-Frame"
    add("p08", B.build_08(), "print", COL["cframe"], "x", "r3_08 saddle + hanger plate", G, "r3_08")
    add("p08d", B.build_08d(), "print", COL["cframe"], "x", "r3_08d upper arm", G, "r3_08d")
    add("p08e", B.build_08e(), "print", COL["cframe"], "x", "r3_08e X nut tower (flipped 180 deg, foot holes on the right MGN12H bolts)", G, "r3_08e")
    add("p08c", B.build_08c(), "print", COL["cframe"], "x", "r3_08c nozzle holder", G, "r3_08c")
    add("p09", B.build_09(), "print", COL["cframe"], "x", "r3_09 lower under-pass arm", G, "r3_09")
    add("p10", B.build_10(), "print", COL["cframe"], "x", "r3_10 take-up bracket", G, "r3_10")
    # Rev 3.3f: 3-piece brass Tr8x2 spring-loaded anti-backlash nut, hanging in open air off the +X face of the tower wall (X = XC+22)
    xf = XC + 22.0
    add("nutX_flange", tube_x(22, 8.4, xf, xf + 3.5, YB, zs), "hw", "#d9a441", "x", "brass Tr8x2 nut flange 22 mm (X)", G)
    add("nutX_body", tube_x(12.0, 8.4, xf + 3.5, xf + 14.0, YB, zs), "hw", "#c8963a", "x", "brass Tr8x2 main barrel (X)", G)
    add("nutX_spring", tube_x(14.0, 10.6, xf + 14.0, xf + 20.0, YB, zs), "hw", "#adb5bd", "x", "compression spring 14 mm OD (X)", G)
    add("nutX_preload", tube_x(15.0, 8.4, xf + 20.0, xf + 25.0, YB, zs), "hw", "#b8862f", "x", "brass preload nut 15 mm OD (X)", G)
    for i_, (by_, bz_) in enumerate(((YB, 181.0), (YB - 8.0, 173.0), (YB + 8.0, 173.0))):
        add("nboltX%d" % i_, cyl_x(3.0, 166.0, 169.0, by_, bz_) + cyl_x(5.5, 163.0, 166.0, by_, bz_), "hw", COL["hw"], "x", "M3x10 flange bolt from behind (X)", G)
    pul = B.build_09b().translate([0, 0, -PUL_W/2]).rotate([0, 90, 0]).translate([XC, Y_PUL_R, Z_PUL_R])
    add("p09b", pul, "print", COL["cframe"], "x", "r3_09b ABS return pulley", G, "r3_09b")
    # Rev 3.8c (): one r3_09d guide sleeve slides over and glues to the ceramic outer race and spins with it; r3_09e inner-race spacers carry the M8 clamp.
    # Nominal spacers 1.8 + 1.8 (M8x25). Swap spacer sizes to shift the bearing along X (see MANIFEST Rev 3.8a / 3.8c).
    spL, spR = B.SP_L_NOM, B.SP_R_NOM
    bL = B.P09_PLATE_FACE + spL; bR = bL + BRG_W
    fl = B.build_09d()
    add("p09d", fl.rotate([0, 90, 0]).translate([bL + B.RET_RECESS, B.Y_BRG_SLV, Z_BRG_F]), "print", "#0ca678", "x", "r3_09d ceramic guide sleeve (glued to outer race, V-groove centers the wire)", G, "r3_09d")
    add("sp09e_L", B.build_09e(spL).rotate([0, 90, 0]).translate([B.P09_PLATE_FACE, B.Y_BRG_SLV, Z_BRG_F]), "print", "#f4a261", "x", "r3_09e inner-race spacer %.1f mm (-X)" % spL, G, "r3_09e")
    add("sp09e_R", B.build_09e(spR).rotate([0, 90, 0]).translate([bR, B.Y_BRG_SLV, Z_BRG_F]), "print", "#f4a261", "x", "r3_09e inner-race spacer %.1f mm (+X)", G, "r3_09e")
    add("brg_front", tube_x(BRG_D, 8.0, bL, bR, B.Y_BRG_SLV, Z_BRG_F), "hw", "#e9ecef", "x", "608-2RS ceramic bearing (submerged guide)", G)
    for tag, yy, zz in (("front", B.Y_BRG_SLV, Z_BRG_F), ("rear", Y_PUL_R, Z_PUL_R)):
        # Rev 3.8a: front nut sits on the +X inner-race spacer (nominal unchanged at X 155.3); shank drawn to the M8x25 tip (X 165.0)
        n0 = (bR + spR) if tag == "front" else XC + 5.3
        add("bolt_"+tag, cyl_x(8, XC-10, XC+15.0, yy, zz), "hw", COL["hw"], "x", "M8x25 bolt", G)
        add("bolthead_"+tag, cyl_x(13, XC-15.3, XC-10, yy, zz, 6), "hw", COL["hw"], "x", "bolt head", G)
        add("nut_"+tag, tube_x(14.4, 8.0, n0, n0 + 6.5, yy, zz, 6), "hw", COL["hw"], "x", "M8 nut", G)
    # nozzles + power feed
    def nozzle(zl):
        return from_tm(trimesh.util.concatenate([to_tm(Manifold.cylinder(TIP_L, 0.5, 3.0, 48).translate([XC, YW, zl-TIP_L])),
                                                 to_tm(hexprism_z(HEX_AF, zl, zl+HEX_H, XC, YW)),
                                                 to_tm(Manifold.cylinder(TH, 3.0, 3.0, 48).translate([XC, YW, zl+HEX_H]))]))
    add("nozzle_power", Manifold.cylinder(TIP_L, 0.5, 3.0, 48).translate([XC, YW, LEDGE_Z-TIP_L]) + hexprism_z(HEX_AF, LEDGE_Z, LEDGE_Z+HEX_H, XC, YW).translate([-XC, -YW, 0]).rotate([0, 0, 30]).translate([XC, YW, 0]) + Manifold.cylinder(TH, 3.0, 3.0, 48).translate([XC, YW, LEDGE_Z+HEX_H]), "hw", "#e6b800", "x", "MK8 brass nozzle (power feed)", G)
    zt = LEDGE_Z + HEX_H
    add("ring_terminal", cyl_z(13, zt, zt+0.8, XC, YW, 48) - cyl_z(6.2, zt-1, zt+2, XC, YW, 48), "hw", "#212529", "x", "black 18 AWG ring terminal (-)", G)
    add("washer_m6", cyl_z(12.0, zt+0.8, zt+1.8, XC, YW, 48) - cyl_z(6.4, zt, zt+3, XC, YW, 48), "hw", COL["hw"], "x", "M6 washer (1.0 mm)", G)
    add("nut_m6", cyl_z(11.5, zt+1.8, zt+5.0, XC, YW, 6) - cyl_z(6.0, zt, zt+6, XC, YW, 48), "hw", COL["hw"], "x", "M6 thin nut (3.2 mm, full 5.0 mm exposed thread)", G)
    lead = seg((YW, zt+1.9), (YW, zt+1.9), 3.2) if False else None
    lead_h = from_tm(trimesh.creation.cylinder(radius=1.4, segment=[[XC+6.3, YW, zt+1.9], [XC+12, YW, zt+1.9]], sections=16))
    lead_v = from_tm(trimesh.creation.cylinder(radius=1.4, segment=[[XC+12, YW, zt+1.9], [XC+12, YW, 176.0]], sections=16))
    add("lead_black", lead_h + lead_v, "wire", "#212529", "x", "black 18 AWG lead (-) to nozzle", G)
    # ---- Rev 3.3e carriage wire supply: spool in a cradle on the X carriage directly above the MGN12H ----
    SGP = "Stationary Wire Supply"
    add("p08f", B.build_08f(), "print", COL["post"], "x", "r3_08f spool cradle (M8 axle at Y 336, Z 218; bolts to saddle plate and hanger)", SGP, "r3_08f")
    zc_, yc_ = SPOOL_ZC, SPOOL_YC
    # : the designer's spool is 45 mm wide (X 127.5..172.5); 2 mm flanges. Sits in the 51 mm inner gap with 2 mm felt (left) and 2 mm plain washer (right), 1 mm running clearance each side.
    spool = (cyl_x(SP_FL_D, XC - 22.5, XC - 20.5, yc_, zc_, 48) + cyl_x(SP_FL_D, XC + 20.5, XC + 22.5, yc_, zc_, 48) + cyl_x(SP_BARREL_D, XC - 22.5, XC + 22.5, yc_, zc_, 48)) - cyl_x(SP_BORE, XC - 23.5, XC + 23.5, yc_, zc_, 24)
    add("spool_supply", spool, "hw", "#ffa94d", "x", "supply spool, 45 mm wide as measured by the designer (48 mm flange, 24 barrel, bore 10); rides on the carriage", SGP)
    add("bolt_spool", cyl_x(4.0, XC - 33.5, XC + 43.5, yc_, zc_, 24) + cyl_x(7.5, XC - 36.8, XC - 31.5, yc_, zc_, 6), "hw", COL["hw"], "x", "M8x75 spool axle bolt (hex head left)", SGP)
    add("nut_adjust", tube_x(14.4, 8.0, XC + 31.5, XC + 38.0, yc_, zc_, 6), "hw", COL["hw"], "x", "M8 nylon-lock nut (axle, right)", SGP)
    add("felt_spool", tube_x(18.0, 8.4, XC - 24.5, XC - 22.5, yc_, zc_, 32) , "hw", "#868e96", "x", "felt drag washer (left)", SGP)
    add("washer_spool", tube_x(18.0, 8.4, XC + 22.5, XC + 24.5, yc_, zc_, 32), "hw", "#adb5bd", "x", "M8 plain washer (right)", SGP)
    # Rev 3.8: front tie bolts ctie_f0/ctie_f1 removed; single rear-center vertical M3x12 + captive nut
    _zt = PL_Z1 + B.CRADLE_RB_BAR_H_116
    add("cscrew_r0", cyl_z(3.0, _zt - 12.0, _zt, XC, B.CRADLE_RB_Y_116) + cyl_z(5.5, _zt, _zt + 3.0, XC, B.CRADLE_RB_Y_116), "hw", COL["hw"], "x", "M3x12 rear-center cradle bolt (down through r3_08f rear crossbar into captive nut in r3_08 tail)", SGP)
    add("cnut_r0", hexprism_z(5.43, B.CRADLE_RB_SLOT_Z0_116, B.CRADLE_RB_SLOT_Z0_116 + 2.4, XC, B.CRADLE_RB_Y_116) - cyl_z(2.5, 150.0, 170.0, XC, B.CRADLE_RB_Y_116), "hw", COL["hw"], "x", "M3 captive nut (5.43 AF) in rear-entry slot of r3_08 tail", SGP)
    add("pul_F3", cyl_x(2*F_R, XC-F_W/2, XC+F_W/2, F3_Y, F3_Z, 48) - cyl_x(3.0, XC-3, XC+3, F3_Y, F3_Z, 24), "hw", "#e9ecef", "x", "F3 623 V-groove pulley (above the guide)", G)
    add("bolt_F3", cyl_x(3.0, XC-12.0, XC+2.4, F3_Y, F3_Z, 24) + cyl_x(5.5, XC-13.5, XC-12.0, F3_Y, F3_Z, 24), "hw", COL["hw"], "x", "M3x16 F3 axle bolt (cantilever)", G)
    add("nut_F3", tube_x(6.0, 3.0, XC+2.4, XC+4.6, F3_Y, F3_Z, 6), "hw", COL["hw"], "x", "M3 nut (F3)", G)
    #  (Rev 3.8u): second upper pulley F4, same 623 V-groove pulley, M3x16 cantilever axle and M3 nut as F3
    add("pul_F4", cyl_x(2*F_R, XC-F_W/2, XC+F_W/2, B.F4_Y_LD137, B.F4_Z_LD137, 48) - cyl_x(3.0, XC-3, XC+3, B.F4_Y_LD137, B.F4_Z_LD137, 24), "hw", "#e9ecef", "x", "F4 623 V-groove pulley (second upper guide, Rev 3.8w: adjustable along Y 166.15..174.00)", G)
    add("bolt_F4", cyl_x(3.0, XC-12.0, XC+2.4, B.F4_Y_LD137, B.F4_Z_LD137, 24) + cyl_x(5.5, XC-13.5, XC-12.0, B.F4_Y_LD137, B.F4_Z_LD137, 24), "hw", COL["hw"], "x", "M3x16 F4 axle bolt (cantilever)", G)
    add("nut_F4", tube_x(6.0, 3.0, XC+2.4, XC+4.6, B.F4_Y_LD137, B.F4_Z_LD137, 6), "hw", COL["hw"], "x", "M3 nut (F4)", G)
    # take-up
    import takeup34 as TK
    for nm, (man_, kind_, col_, lab_) in TK.items().items():
        col_ = COL.get(col_, col_)
        add(nm, man_, kind_, col_, "x", lab_, G)
    # wires
    P_top = (YW, G_LEDGE_Z + HEX_H + TH)
    stat, span, carr = wire_polys(XC)
    add("wire_sup_carr", poly3(carr), "wire", COL["wire"], "x", "28 AWG supply wire: carriage spool, straight run to F3, wrap, snake behind the column side of F4, 8.0 deg into the nozzle top (Rev 3.8v)", SGP)
    # Rev 3.8d: front bearing axis at Y_BRG_SLV = 182.327, so the sleeve wire centre (R 12.327) touches at 180 deg: cutting wire vertical at Y 170.
    R_WIRE_SLV = B.SLV_ROOT_R + 0.125 * math.sqrt(2.0)
    _tt = 180.0
    _tp = (B.Y_BRG_SLV + R_WIRE_SLV*math.cos(math.radians(_tt)), Z_BRG_F + R_WIRE_SLV*math.sin(math.radians(_tt)))
    add("wire_cut", seg((YW, NOZ_TOP_Z_LD137), _tp, 0.8), "wire", COL["wire"], "x", "cutting wire (vertical, Rev 3.8d bearing moved rearward; from the nozzle top, Rev 3.8u)", G)
    def arc(cy_, cz_, R, a0, a1, n=14):
        return [(cy_ + R*math.cos(math.radians(a)), cz_ + R*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
    # Rev 3.8m (): direct drive restored (Rev 3.6g). Rev 3.8c: wrap on the sleeve, then the bottom run rises 0.76 deg to the rear pulley bottom (groove root R 10.0)
    # : r3_10d spool shrunk to a 12 mm barrel. The rear-side external common tangent from the rear pulley to the spool barrel
    # leaves the pulley at 3.834 deg (was 0 deg, straight up the stem, for the 28 mm barrel) and meets the barrel at its rear-upper side.
    _Rs = TK.SP_BARREL_D / 2.0
    _dy, _dz = TK_Y - Y_PUL_R, TK_Z - Z_PUL_R
    _th = math.atan2(_dz, _dy) - math.acos((R_WIRE_PUL - _Rs) / math.hypot(_dy, _dz))
    _deg = math.degrees(_th) % 360.0
    _ts = (TK_Y + _Rs * math.cos(_th), TK_Z + _Rs * math.sin(_th))
    poly = [_tp] + arc(B.Y_BRG_SLV, Z_BRG_F, R_WIRE_SLV, _tt, 270.775) + arc(Y_PUL_R, Z_PUL_R, R_WIRE_PUL, 270, 360.0 + _deg) + [_ts]
    ret = None
    for i in range(len(poly)-1):
        s_ = seg(poly[i], poly[i+1], 0.64); ret = s_ if ret is None else ret + s_
    add("wire_return", ret, "wire", COL["wire_ret"], "x", "spent wire (under-pass, stem, take-up)", G)
    import elec_rev32 as E
    IE = "Internal Electronics"
    # : old Logic / Power boards lived in r3_13 / r3_11; they are now the vertical boards inside r3_17a
    for dct, kind, mv in ((E.external_items(), "elec", False),):
        for nm, (man_, col_, lab_) in dct.items():
            add(nm, man_.translate(list(BOX_SHIFT)) if mv else man_, kind, col_, "", lab_, IE)
    add("p16", B.build_16(), "print", COL["print_"], "", "r3_16 resistor hold-down clip (bolts into bar_Rr top T-slot, side-slot hooks)", IE, "r3_16")
    add("p18", B.build_18(), "print", COL["print_"], "", "r3_18 outside corner bracket, rear-left base corner (bar_L + bar_Rr outside faces, 4 x M3x12 sliding T-nuts)", "Frame", "r3_18")
    S["_labels"] = E.label_list()
    S["_meta"] = dict(P_top=P_top, zt=zt, TK=(TK_Y, TK_Z, TK_R))
    relocate_y_rev34(S)
    return S

# ---- Rev 3.4 Option 2: Y axis on bar_R, Y motor at rear-right ----
Y_STATIC_34 = ("railY", "p03_Y", "bolts_03y", "tnuts_03y", "p04_Y", "motY", "shaftY", "coupY", "screwY", "brgY")
Y_ENDS_34 = ("p03_Y", "bolts_03y", "tnuts_03y", "motY", "shaftY", "coupY", "p04_Y", "brgY")
def relocate_y_rev34(S):
    for n, it in S.items():
        if n.startswith("_"): continue
        if it.grp == "y" or n in Y_STATIC_34:
            it.man = it.man.mirror([1, 0, 0]).translate([300.0, 0.0, 0.0])
    for n in Y_ENDS_34:   # mirror X then mirror Y == 180 deg rotation about Z through (150, 170)
        S[n].man = S[n].man.mirror([0, 1, 0]).translate([0.0, 340.0, 0.0])
    S["p03_Y"].label = "r3_03y Y motor L-corner bracket (bar_R + bar_Rr, rear-right, 4 x M3)"
    S["p04_Y"].label = "r3_04y Y front end block (front-right, trimmed 04)"
    S["p05"].label = "r3_05 riser + bridge on bar_R (mirrored left-right, Rev 3.4)"
    S["p06"].label = "r3_06 roller yoke + riser + bridge on bar_L (moved across, same part)"


MOVE_X = ("x",); 
def shifted(it, xw, yt):
    dx = (xw - XC) if it.grp == "x" else 0.0
    dy = (yt - YT_NOM) if it.grp == "y" else 0.0
    return it.man.translate([dx, dy, 0.0]) if (dx or dy) else it.man

MATED = {frozenset(p) for p in [
 ("motY","shaftY"),("shaftY","coupY"),("coupY","screwY"),("screwY","brgY"),("brgY","p04_Y"),
 ("motX","shaftX"),("shaftX","coupX"),("coupX","screwX"),("screwX","brgX"),("brgX","p04_X"),
 ("railY","carY"),("railX","carX"),("tank","tank_rim"),("tank","tank_cradle"),("tank_rim","tank_cradle"),
 ("beam","railX"),("p08f","bolt_spool"),("p08f","nut_adjust"),("p08f","felt_spool"),("p08f","washer_spool"),("bolt_spool","spool_supply"),("bolt_spool","felt_spool"),("bolt_spool","washer_spool"),("bolt_spool","nut_adjust"),("spool_supply","felt_spool"),("spool_supply","washer_spool"),("nut_adjust","washer_spool"),("p08","p08f"),("cscrew_r0","p08"),("cscrew_r0","p08f"),("cscrew_r0","cnut_r0"),("cnut_r0","p08"),("cnut_r0","p08f"),("cbscrew0","cbnut0"),("cbscrew1","cbnut1"),("cbscrew0","crossbar"),("cbscrew1","crossbar"),("clamp0","cjack0"),("clamp1","cjack1"),("lb_standoffs","p13"),("pb_standoffs","p11"),("box_ear_spacers","p11"),("box_ear_spacers","p13"),("box_ear_screws","p11"),("box_ear_screws","p13"),("res50w","bar_Rr"),("box_ear_screws","col_L"),("box_ear_screws","col_R"),("res_tnuts","bar_Rr"),("p16","res50w"),("p16","bar_Rr"),("p16","res_screws"),("p16","bar_L"),("res_tnuts","res50w"),("res_tnuts","res_screws"),("box_ear_spacers","col_L"),("box_ear_spacers","col_R"),("box_ear_screws","box_ear_spacers"),("res50w","res_screws"),("res_screws","bar_Rr"),
]}
