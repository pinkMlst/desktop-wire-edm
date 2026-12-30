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
def wire_polys(xw):
    """supply wire polylines: static (spool -> F1), span (F1 -> F2, stretches with X), carriage (F2 -> hanger -> F3 -> plumb)"""
    sp = SPOOL
    stat = [(sp["xs"], F0[1] + F_R, Z_RUN)] + arc_pts(F0, F_R, 90, 0, lambda a, b: (a, b, Z_RUN)) + [(F1[0] + F_R, F1[1], Z_RUN)] + arc_pts(F1, F_R, 0, -90, lambda a, b: (a, b, Z_RUN))
    span = [(F1[0], Y_RUN, Z_RUN), (xw + F2_DX, Y_RUN, Z_RUN)]
    f2c = (xw + F2_DX, F2_Y)
    carr = arc_pts(f2c, F_R, 90, 180, lambda a, b: (a, b, Z_RUN)) + [(xw, F3_Y, Z_RUN)] \
        + arc_pts((F3_Y, F3_Z), F_R, 90, 180, lambda a, b: (xw, a, b)) + [(xw, YW, P_TOP_Z)]
    return stat, span, carr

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
    rim = srr.load_stl(srr.RIMS + "edm_tank_top_rim_installed_orientation.stl")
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
    for sd, cx_ in COL_X.items():
        add("col_" + sd, box(cx_ - 10, cx_ + 10, YB - 10, YB + 10, COL_Z0, COL_Z1), "bar", COL["bar"], "", "2020 column %s (cut 108.0 mm)" % sd, "Frame")
    T02 = sr.load_stl(sr.STL_R1 + "02_2020_t_plate_x6.stl")
    def tplate(cx_, top):
        tq = T02.copy(); Mx = np.eye(4)
        Mx[:3, :] = [[0, 1, 0, cx_ - 30], [0, 0, -1, YB - 10], [-1, 0, 0, 148.0]] if top else [[0, -1, 0, cx_ + 30], [0, 0, -1, YB - 10], [1, 0, 0, 0.0]]
        tq.apply_transform(Mx); return from_tm(tq)
    for sd, cx_ in COL_X.items():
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
    for sd, cx_ in COL_X.items():
        add("tplr_bot_" + sd, tplate_rear(cx_, False), "plate", COL["plate"], "", "02 T plate, REAR, column-to-base (%s)" % sd, "Frame", "02")   # Rev 3.3b: the rear column-to-beam joints are locked by the box bases (6 T plates in total)
    EL = "Electronics Boxes"
    add("p13", R33.build_13(), "print", COL["box_l"], "", "r3_13 logic box base (U-slots + integrated rear T-bracket: 2 M3 beam, 2 M3 column)", EL, "r3_13")
    add("p14", R33.build_14(), "print", COL["box_l"], "", "r3_14 logic box lid (strain-relief teeth)", EL, "r3_14")
    add("p11", R33.build_11(), "print", COL["box_p"], "", "r3_11 power box base (U-slots + integrated rear T-bracket: 2 M3 beam, 2 M3 column)", EL, "r3_11")
    add("p12", R33.build_12(), "print", COL["box_p"], "", "r3_12 power box lid (strain-relief teeth)", EL, "r3_12")
    # Rev 3.3b: bracket bolts (M3 x 10, heads on the plate rear face Y 345) and sliding T-nuts in the beam / column rear T-slots
    for kk, nm in (("logic", "L"), ("power", "P")):
        bd = R33.BRK[kk]; bl = None; tt = None
        for (x, z) in bd["beam"]:
            h_ = cyl_y(3.0, 335.0, 345.0, x, z, 16) + cyl_y(5.5, 345.0, 348.0, x, z, 24); t_ = box(x - 5.0, x + 5.0, 335.6, 339.0, z - 3.0, z + 3.0)
            bl = h_ if bl is None else bl + h_; tt = t_ if tt is None else tt + t_
        for (x, z) in bd["col"]:
            bl = bl + cyl_y(3.0, 335.0, 345.0, x, z, 16) + cyl_y(5.5, 345.0, 348.0, x, z, 24); tt = tt + box(x - 3.0, x + 3.0, 335.6, 339.0, z - 5.0, z + 5.0)
        add("bolts_br_" + nm, bl, "hw", COL["hw"], "", "M3 x 10 bolts (4) of the %s box bracket: 2 into the beam rear T-slot, 2 into the column rear T-slot" % kk, EL)
        add("tnuts_br_" + nm, tt, "hw", "#adb5bd", "", "M3 sliding T-nuts (4) of the %s box bracket" % kk, EL)
    # ---------------- Rev 3.1 benchtop: DROK PSU, Uno + CNC shield tray (all stationary) ----------------
    P_ = PSU
    add("psu_body", box(P_["x0"], P_["x1"], P_["y0"], P_["y1"] - 2, P_["z0"], P_["z1"]), "elec", "#adb5bd", "", "DROK 0-60 V 8 A bench PSU 215x115x50 (metal cage)", EL)
    add("psu_panel", box(P_["x0"], P_["x1"], P_["y1"] - 2, P_["y1"], P_["z0"], P_["z1"]), "elec", "#343a40", "", "DROK front panel (faces rear, +Y)", EL)
    add("psu_display", box(P_["x0"] + 20, P_["x0"] + 80, P_["y1"], P_["y1"] + 0.8, 20, 38), "elec", "#7a1f1f", "", "DROK display", EL)
    add("psu_knobs", cyl_y(22, P_["y1"], P_["y1"] + 13, 165.0, 22) + cyl_y(22, P_["y1"], P_["y1"] + 13, 195.0, 22), "elec", "#212529", "", "DROK V / I knobs", EL)
    add("psu_post_pos", cyl_y(13, P_["y1"], P_["y1"] + 14, 232.0, 24) + cyl_y(15, P_["y1"] + 9, P_["y1"] + 14, 232.0, 24), "elec", "#e03131", "", "DROK output + terminal", EL)
    add("psu_post_neg", cyl_y(13, P_["y1"], P_["y1"] + 14, 250.0, 24) + cyl_y(15, P_["y1"] + 9, P_["y1"] + 14, 250.0, 24), "elec", "#212529", "", "DROK output - terminal", EL)
    add("psu_switch", box(P_["x0"] - 4, P_["x0"], 395, 421, 20, 32) + box(P_["x0"] - 6, P_["x0"] - 4, 402, 410, 23, 29), "elec", "#c92a2a", "", "DROK 110/220 V side switch", EL)
    add("p15a", R33.build_15a(), "print", COL["box_l"], "", "r3_15a Uno + CNC shield enclosure base", EL, "r3_15a")
    add("p15b", R33.build_15b(), "print", COL["box_l"], "", "r3_15b Uno + CNC shield vented lid", EL, "r3_15b")
    def U(x0, x1, y0, y1, z0, z1): return box(UNO_X0 + x0, UNO_X0 + x1, UNO_Y0 + y0, UNO_Y0 + y1, z0, z1)
    uz = UNO_Z0; uz1 = uz + 1.6; hz1 = uz1 + 11.5; sz1 = hz1 + 1.6; dz1 = sz1 + 8.5; dz2 = dz1 + 1.5
    pcb = U(0, 68.58, 0, 53.34, uz, uz1)
    for hx, hy in UNO_HOLES: pcb -= cyl_z(3.2, uz - 1, uz1 + 1, UNO_X0 + hx, UNO_Y0 + hy)
    add("uno_pcb", pcb, "elec", "#0b7285", "", "Arduino Uno R3 (68.6 x 53.3)", EL)
    add("uno_usb", U(-6.3, 9.7, 38.5, 50.5, uz1, uz1 + 10.9) + U(-2.0, 11.0, 4.0, 18.0, uz1, uz1 + 10.9), "elec", "#868e96", "", "Uno USB-B and DC jack", EL)
    add("uno_headers", U(18.0, 65.0, 1.0, 3.5, uz1, hz1) + U(18.0, 65.0, 49.8, 52.3, uz1, hz1), "elec", "#212529", "", "stacking headers", EL)
    add("shield_pcb", U(0, 68.58, 0, 53.34, hz1, sz1), "elec", "#1c7ed6", "", "CNC Shield V3", EL)
    add("shield_term", U(1.0, 11.0, 22.0, 36.0, sz1, sz1 + 10.0), "elec", "#74c0fc", "", "shield 12-36 V blue motor power terminal", EL)
    for nm, xc_ in (("x", 30.0), ("y", 47.0)):
        add("shield_sock_" + nm, U(xc_ - 6.4, xc_ - 3.9, 19.8, 40.1, sz1, dz1) + U(xc_ + 3.9, xc_ + 6.4, 19.8, 40.1, sz1, dz1), "elec", "#212529", "", "driver socket " + nm.upper(), EL)
        add("a4988_" + nm, U(xc_ - 7.62, xc_ + 7.62, 19.8, 40.1, dz1, dz2), "elec", "#e03131", "", "A4988 driver (" + nm.upper() + " axis)", EL)
        add("a4988_sink_" + nm, U(xc_ - 4.5, xc_ + 4.5, 25.0, 30.5, dz2, dz2 + 4.5), "elec", "#ced4da", "", "A4988 heatsink " + nm.upper(), EL)
    add("shield_motor_pins", U(26.0, 36.2, 6.0, 8.5, sz1, dz1) + U(42.0, 52.2, 6.0, 8.5, sz1, dz1), "elec", "#212529", "", "shield X / Y motor headers", EL)
    # ---------------- table group (moves in Y) ----------------
    G = "Dual-Supported Y 3-Sided U-Table + Clamps"
    add("p05", B.build_05(), "print", COL["yfeed"], "y", "r3_05 left riser + bridge", G, "r3_05")
    add("p05b", B.build_05b(), "print", COL["yfeed"], "y", "r3_05b Y nut tower", G, "r3_05b")
    add("nutY_flange", tube_y(22, 8.4, cy-6.5, cy-3, xL, SHAFT_Z), "hw", COL["hw"], "y", "Tr8x2 nut flange (Y)", G)
    add("nutY_body", tube_y(10, 8.4, cy-18, cy-6.5, xL, SHAFT_Z), "hw", COL["hw"], "y", "Tr8x2 nut body (Y)", G)
    add("p06", B.build_06(), "print", COL["yfeed"], "y", "r3_06 right roller yoke + riser + bridge", G, "r3_06")
    for i, dy in enumerate((-20.0, 20.0)):
        o = B.XR - 330.0
        add(f"rollR{i}", tube_x(22, 8, 326.5+o, 333.5+o, cy+dy, 31.0), "hw", COL["hw"], "y", "608ZZ roller on bar_R", G)
        add(f"rboltR{i}", cyl_x(8, 307.5+o, 353.7+o, cy+dy, 31.0), "hw", COL["hw"], "y", "M8x46 roller bolt", G)
        add(f"rboltHR{i}", cyl_x(13, 307.5+o, 312.8+o, cy+dy, 31.0, 6), "hw", COL["hw"], "y", "bolt head", G)
        add(f"rnutR{i}", tube_x(14.4, 8, 347.2+o, 353.7+o, cy+dy, 31.0, 6), "hw", COL["hw"], "y", "M8 nut", G)
        add(f"rspcI{i}", tube_x(12, 8.4, 319.4+o, 326.5+o, cy+dy, 31.0), "hw", COL["hw"], "y", "spacer", G)
        add(f"rspcO{i}", tube_x(12, 8.4, 333.5+o, 340.6+o, cy+dy, 31.0), "hw", COL["hw"], "y", "spacer", G)
    add("utable", B.build_07(), "print", COL["table"], "y", "r3_07 stationary U table (3 sides)", G, "r3_07")
    yt = YT_NOM
    if variant == "plate":
        t = 20.0
        for i, xc in enumerate(CL_XC):
            add(f"clamp{i}", B.build_07b().translate([xc, yt - 0.5, 41.0 + t]), "print", COL["table"], "y", "r3_07b strap clamp", G, "r3_07b")
            add(f"cscrew{i}", cyl_z(3, 36.4, 67 + 0.0, xc, yt + 7.0) + cyl_z(6, 67, 69, xc, yt + 7.0), "hw", COL["hw"], "y", "M3 clamp screw", G)
            add(f"cnut{i}", (hexprism_z(5.5, 34.0, 36.4, 0, 0).rotate([0,0,30]).translate([xc, yt + 7.0, 0])) - cyl_z(3.0, 33, 38, xc, yt + 7.0), "hw", COL["hw"], "y", "M3 T-nut", G)
            add(f"cjack{i}", cyl_z(3, 41.0, 41.0 + t + 3.0, xc, yt + 1.0), "hw", COL["hw"], "y", "M3 jack screw", G)
        add("blank", box(BL_X0, BL_X1, yt + PART_EDGE, yt + PART_EDGE + D_CUT, 41, 41 + t), "blank", COL["blank"], "y", "steel blank %.1fx%.1fx20" % (BL_X1-BL_X0, D_CUT), "Workpiece")
        pass
    else:
        add("crossbar", B.build_07c().translate([0, yt + 10, 41.0]), "print", COL["table"], "y", "r3_07c small-part crossbar", G, "r3_07c")
        add("blank", box(XC - 30, XC + 30, yt + 24, yt + 64, 49, 64), "blank", COL["blank"], "y", "small blank 60x40x15", "Workpiece")
    # ---------------- moving C-frame (X group) ----------------
    G = "Moving-X Wire C-Frame"
    add("p08", B.build_08(), "print", COL["cframe"], "x", "r3_08 saddle + hanger plate", G, "r3_08")
    add("p08d", B.build_08d(), "print", COL["cframe"], "x", "r3_08d upper arm", G, "r3_08d")
    add("p08e", B.build_08e(), "print", COL["cframe"], "x", "r3_08e X nut tower", G, "r3_08e")
    add("p08c", B.build_08c(), "print", COL["cframe"], "x", "r3_08c nozzle holder", G, "r3_08c")
    add("p09", B.build_09(), "print", COL["cframe"], "x", "r3_09 lower under-pass arm", G, "r3_09")
    add("p10", B.build_10(), "print", COL["cframe"], "x", "r3_10 take-up bracket", G, "r3_10")
    add("nutX_flange", tube_x(22, 8.4, XC-6.5, XC-3.0, YB, zs), "hw", COL["hw"], "x", "Tr8x2 nut flange (X)", G)
    add("nutX_body", tube_x(10, 8.4, XC-18.0, XC-6.5, YB, zs), "hw", COL["hw"], "x", "Tr8x2 nut body (X)", G)
    pul = B.build_09b().translate([0, 0, -PUL_W/2]).rotate([0, 90, 0]).translate([XC, Y_PUL_R, Z_PUL_R])
    add("p09b", pul, "print", COL["cframe"], "x", "r3_09b ABS return pulley", G, "r3_09b")
    fl = B.build_09d()
    add("p09d_A", fl.rotate([0, 90, 0]).translate([XC-5.3, Y_BRG_F, Z_BRG_F]), "print", COL["cframe"], "x", "r3_09d retainer flange", G, "r3_09d")
    add("p09d_B", fl.rotate([0, -90, 0]).translate([XC+5.3, Y_BRG_F, Z_BRG_F]), "print", COL["cframe"], "x", "r3_09d retainer flange", G, "r3_09d")
    add("brg_front", tube_x(BRG_D, 8.0, XC-3.5, XC+3.5, Y_BRG_F, Z_BRG_F), "hw", "#e9ecef", "x", "608-2RS ceramic bearing (submerged guide)", G)
    for tag, yy, zz in (("front", Y_BRG_F, Z_BRG_F), ("rear", Y_PUL_R, Z_PUL_R)):
        add("bolt_"+tag, cyl_x(8, XC-10, XC+11.8, yy, zz), "hw", COL["hw"], "x", "M8x25 bolt", G)
        add("bolthead_"+tag, cyl_x(13, XC-15.3, XC-10, yy, zz, 6), "hw", COL["hw"], "x", "bolt head", G)
        add("nut_"+tag, tube_x(14.4, 8.0, XC+5.3, XC+11.8, yy, zz, 6), "hw", COL["hw"], "x", "M8 nut", G)
    # nozzles + power feed
    def nozzle(zl):
        return from_tm(trimesh.util.concatenate([to_tm(Manifold.cylinder(TIP_L, 0.5, 3.0, 48).translate([XC, YW, zl-TIP_L])),
                                                 to_tm(hexprism_z(HEX_AF, zl, zl+HEX_H, XC, YW)),
                                                 to_tm(Manifold.cylinder(TH, 3.0, 3.0, 48).translate([XC, YW, zl+HEX_H]))]))
    add("nozzle_power", Manifold.cylinder(TIP_L, 0.5, 3.0, 48).translate([XC, YW, LEDGE_Z-TIP_L]) + hexprism_z(HEX_AF, LEDGE_Z, LEDGE_Z+HEX_H, XC, YW) + Manifold.cylinder(TH, 3.0, 3.0, 48).translate([XC, YW, LEDGE_Z+HEX_H]), "hw", "#e6b800", "x", "MK8 brass nozzle (power feed)", G)
    add("nozzle_guide", Manifold.cylinder(TIP_L, 0.5, 3.0, 48).translate([XC, YW, G_LEDGE_Z-TIP_L]) + hexprism_z(HEX_AF, G_LEDGE_Z, G_LEDGE_Z+HEX_H, XC, YW) + Manifold.cylinder(TH, 3.0, 3.0, 48).translate([XC, YW, G_LEDGE_Z+HEX_H]), "hw", "#e6b800", "x", "MK8 brass nozzle (guide)", G)
    zt = LEDGE_Z + HEX_H
    add("ring_terminal", cyl_z(13, zt, zt+0.8, XC, YW, 48) - cyl_z(6.2, zt-1, zt+2, XC, YW, 48), "hw", "#212529", "x", "black 18 AWG ring terminal (-)", G)
    add("washer_m6", cyl_z(12.0, zt+0.8, zt+2.4, XC, YW, 48) - cyl_z(6.4, zt, zt+3, XC, YW, 48), "hw", COL["hw"], "x", "M6 washer", G)
    add("nut_m6", cyl_z(11.5, zt+2.4, zt+5.6, XC, YW, 6) - cyl_z(6.0, zt, zt+6, XC, YW, 48), "hw", COL["hw"], "x", "M6 thin nut", G)
    lead = seg((YW, zt+1.9), (YW, zt+1.9), 3.2) if False else None
    lead_h = from_tm(trimesh.creation.cylinder(radius=1.4, segment=[[XC+6.3, YW, zt+1.9], [XC+12, YW, zt+1.9]], sections=16))
    lead_v = from_tm(trimesh.creation.cylinder(radius=1.4, segment=[[XC+12, YW, zt+1.9], [XC+12, YW, 176.0]], sections=16))
    add("lead_black", lead_h + lead_v, "wire", "#212529", "x", "black 18 AWG lead (-) to nozzle", G)
    # ---- Rev 3.3 stationary wire supply: spool above the lane between the boxes (axis along Y), fairlead bridge F0 / F1 at the right end ----
    SGP = "Stationary Wire Supply"
    add("p17", B.build_17(), "print", COL["post"], "", "r3_17 fairlead bridge (F0 + F1)", SGP, "r3_17")
    add("p17b", R33.build_17b(), "print", COL["post"], "", "r3_17b spool riser + slab (beam rear T-slot)", SGP, "r3_17b")
    xs_, ys_, zs_ = SPOOL["xs"], SPOOL["y"], SPOOL["z"]
    sy0, sy1 = ys_ - SP_W / 2, ys_ + SP_W / 2
    spool = (cyl_y(SP_FL_D, sy0, sy0 + 2, xs_, zs_) + cyl_y(SP_FL_D, sy1 - 2, sy1, xs_, zs_) + cyl_y(SP_BARREL_D, sy0, sy1, xs_, zs_)) - cyl_y(SP_BORE, sy0 - 1, sy1 + 1, xs_, zs_, 48)
    add("spool_supply", spool, "hw", "#ffa94d", "", "28 AWG supply spool (assumed 48x32, bore 10), centre mount", SGP)
    add("bolt_spool", cyl_y(8, 344.7, sy1 + 13.0, xs_, zs_), "hw", COL["hw"], "", "M8 axle bolt (cantilever from the riser)", SGP)
    add("bolthead_spool", cyl_y(13, 344.7, 350.0, xs_, zs_, 6), "hw", COL["hw"], "", "axle bolt head", SGP)
    add("nut_adjust", tube_y(14.4, 8.0, sy1 + 0.2, sy1 + 6.7, xs_, zs_, 6), "hw", "#fcc419", "", "drag adjuster nut", SGP)
    add("nut_lock", tube_y(14.4, 8.0, sy1 + 6.7, sy1 + 13.0, xs_, zs_, 6), "hw", COL["hw"], "", "lock nut", SGP)
    def pulz(cx_, cy_):
        return cyl_z(2*F_R, Z_RUN-F_W/2, Z_RUN+F_W/2, cx_, cy_, 48) - cyl_z(3.0, Z_RUN-3, Z_RUN+3, cx_, cy_, 24)
    for nm_, P_F, lab_ in (("F1", F1, "F1 623 V-groove pulley (stationary, turns the wire to run along X)"), ("F0", F0, "F0 623 V-groove pulley (stationary, turns the wire from +X to -Y)")):
        add("pul_" + nm_, pulz(*P_F), "hw", "#e9ecef", "", lab_, SGP)
        add("so_" + nm_, cyl_z(6.0, SHELF["z1"], Z_RUN-F_W/2, P_F[0], P_F[1], 24) - cyl_z(3.2, SHELF["z1"]-1, Z_RUN, P_F[0], P_F[1], 24), "hw", COL["hw"], "", nm_ + " stand-off tube 14 mm", SGP)
        add("bolt_" + nm_, cyl_z(3.0, SHELF["z1"], Z_RUN+F_W/2, P_F[0], P_F[1], 24) + cyl_z(5.5, Z_RUN+F_W/2, Z_RUN+F_W/2+2.0, P_F[0], P_F[1], 24), "hw", COL["hw"], "", "M3x25 " + nm_ + " bolt", SGP)
    add("pul_F2", pulz(XC+F2_DX, F2_Y), "hw", "#e9ecef", "x", "F2 623 V-groove pulley (on C-frame)", G)
    so2 = cyl_z(6.0, PL_Z1, Z_RUN-F_W/2, XC+F2_DX, F2_Y, 24) - cyl_z(3.2, PL_Z1-1, Z_RUN, XC+F2_DX, F2_Y, 24)
    add("so_F2", so2, "hw", COL["hw"], "x", "F2 stand-off tube 11 mm", G)
    add("bolt_F2", cyl_z(3.0, PL_Z1, Z_RUN+F_W/2, XC+F2_DX, F2_Y, 24) + cyl_z(5.5, Z_RUN+F_W/2, Z_RUN+F_W/2+2.0, XC+F2_DX, F2_Y, 24), "hw", COL["hw"], "x", "M3x20 F2 bolt", G)
    add("pul_F3", cyl_x(2*F_R, XC-F_W/2, XC+F_W/2, F3_Y, F3_Z, 48) - cyl_x(3.0, XC-3, XC+3, F3_Y, F3_Z, 24), "hw", "#e9ecef", "x", "F3 623 V-groove pulley (above the guide)", G)
    add("bolt_F3", cyl_x(3.0, XC-10.0, XC+2.4, F3_Y, F3_Z, 24) + cyl_x(5.5, XC-11.5, XC-10.0, F3_Y, F3_Z, 24), "hw", COL["hw"], "x", "M3x16 F3 axle bolt (cantilever)", G)
    add("nut_F3", tube_x(6.0, 3.0, XC+2.4, XC+4.6, F3_Y, F3_Z, 6), "hw", COL["hw"], "x", "M3 nut (F3)", G)
    # take-up
    add("motor_take", box(XC-53, XC-15, TK_Y-18, TK_Y+18, TK_Z-18, TK_Z+18), "motor", COL["motor"], "x", "12 V worm gearmotor (visual)", G)
    add("shaft_take", cyl_x(6, XC-15, XC+3, TK_Y, TK_Z, 32), "hw", COL["hw"], "x", "motor shaft", G)
    add("spool_take", tube_x(2*TK_R, 6.0, XC-9.5, XC+2.5, TK_Y, TK_Z), "hw", "#4dabf7", "x", "take-up spool (isolated plastic)", G)
    # wires
    P_top = (YW, G_LEDGE_Z + HEX_H + TH)
    stat, span, carr = wire_polys(XC)
    add("wire_sup_static", poly3(stat), "wire", COL["wire"], "", "28 AWG supply wire: spool to F1", SGP)
    add("wire_span", poly3(span), "wire", COL["wire"], "span", "28 AWG supply wire: F1 to F2 (stretches with X)", SGP)
    S["wire_span"].bb = np.array([[XW_MIN + F2_DX, Y_RUN - 0.4, Z_RUN - 0.4], [F1[0], Y_RUN + 0.4, Z_RUN + 0.4]])
    add("wire_sup_carr", poly3(carr), "wire", COL["wire"], "x", "28 AWG supply wire: F2, hanger hole, tunnel, F3, plumb drop", G)
    add("wire_cut", seg(P_top, (YW, Z_BRG_F), 0.8), "wire", COL["wire"], "x", "cutting wire (plumb)", G)
    def arc(cy_, cz_, R, a0, a1, n=14):
        return [(cy_ + R*math.cos(math.radians(a)), cz_ + R*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
    poly = arc(Y_BRG_F, Z_BRG_F, R_WIRE_BRG, 180, 270) + arc(Y_PUL_R, Z_PUL_R, R_WIRE_PUL, 270, 360) + [(Y_RET, ARCH_Z0 + 7.0), (Y_RET, TK_Z)]
    ret = None
    for i in range(len(poly)-1):
        s_ = seg(poly[i], poly[i+1], 0.64); ret = s_ if ret is None else ret + s_
    add("wire_return", ret, "wire", COL["wire_ret"], "x", "spent wire (under-pass, stem, take-up)", G)
    import elec_rev32 as E
    IE = "Internal Electronics"
    for dct, kind, mv in ((E.logic_items(), "hw", True), (E.power_items(), "hw", True), (E.external_items(), "elec", False)):
        for nm, (man_, col_, lab_) in dct.items():
            add(nm, man_.translate(list(BOX_SHIFT)) if mv else man_, kind, col_, "", lab_, IE)
    S["_labels"] = E.label_list()
    S["_meta"] = dict(P_top=P_top, zt=zt, TK=(TK_Y, TK_Z, TK_R))
    return S

MOVE_X = ("x",); 
def shifted(it, xw, yt):
    if it.grp == "span":
        return poly3(wire_polys(xw)[1])
    dx = (xw - XC) if it.grp == "x" else 0.0
    dy = (yt - YT_NOM) if it.grp == "y" else 0.0
    return it.man.translate([dx, dy, 0.0]) if (dx or dy) else it.man

MATED = {frozenset(p) for p in [
 ("motY","shaftY"),("shaftY","coupY"),("coupY","screwY"),("screwY","brgY"),("brgY","p04_Y"),
 ("motX","shaftX"),("shaftX","coupX"),("coupX","screwX"),("screwX","brgX"),("brgX","p04_X"),
 ("railY","carY"),("railX","carX"),("tank","tank_rim"),("tank","tank_cradle"),("tank_rim","tank_cradle"),
 ("beam","railX"),("clamp0","cjack0"),("clamp1","cjack1"),("lb_standoffs","p13"),("pb_standoffs","p11"),("box_ear_spacers","p11"),("box_ear_spacers","p13"),("box_ear_screws","p11"),("box_ear_screws","p13"),("res50w","bar_Rr"),("box_ear_screws","col_L"),("box_ear_screws","col_R"),("res_tnuts","bar_Rr"),("res_tnuts","res50w"),("res_tnuts","res_screws"),("box_ear_spacers","col_L"),("box_ear_spacers","col_R"),("box_ear_screws","box_ear_spacers"),("res50w","res_screws"),("res_screws","bar_Rr"),
]}
