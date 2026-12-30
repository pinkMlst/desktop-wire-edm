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
    carr = [(xw + u, Ps[0], Ps[1])] + wrap + [(xw, YW, P_TOP_Z)]
    return [], [], carr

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
        cb_y = yt + 24.0                      # crossbar M3 holes (local Y 10) land at yt+34, inside the side T-slots (yt+22..46)
        add("crossbar", B.build_07c().translate([0, cb_y, 41.0]), "print", COL["table"], "y", "r3_07c small-part crossbar (bolts across both side Y-slots)", G, "r3_07c")
        for i, xx in enumerate(B.SIDE_SLOT_X):
            add(f"cbscrew{i}", cyl_z(3, 36.4, 46.0, xx, cb_y + 10.0) + cyl_z(6, 46.0, 49.0, xx, cb_y + 10.0), "hw", COL["hw"], "y", "M3x14 crossbar screw (head recessed)", G)
            add(f"cbnut{i}", (hexprism_z(5.5, 34.0, 36.4, 0, 0).rotate([0,0,0]).translate([xx, cb_y + 10.0, 0])) - cyl_z(3.0, 33, 38, xx, cb_y + 10.0), "hw", COL["hw"], "y", "M3 T-nut (side slot)", G)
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
    # ---- Rev 3.3e carriage wire supply: spool in a cradle on the X carriage directly above the MGN12H ----
    SGP = "Stationary Wire Supply"
    add("p08f", B.build_08f(), "print", COL["post"], "x", "r3_08f spool cradle (M8 axle at Y 336, Z 218; bolts to saddle plate and hanger)", SGP, "r3_08f")
    zc_, yc_ = SPOOL_ZC, SPOOL_YC
    spool = (cyl_x(SP_FL_D, XC - 16, XC - 14, yc_, zc_, 48) + cyl_x(SP_FL_D, XC + 14, XC + 16, yc_, zc_, 48) + cyl_x(SP_BARREL_D, XC - 16, XC + 16, yc_, zc_, 48)) - cyl_x(SP_BORE, XC - 17, XC + 17, yc_, zc_, 24)
    add("spool_supply", spool, "hw", "#ffa94d", "x", "28 AWG supply spool (assumed 48 mm flange, 32 wide, 24 barrel, bore 10); rides on the carriage", SGP)
    add("bolt_spool", cyl_x(4.0, XC - 26, XC + 30.5, yc_, zc_, 24) + cyl_x(7.5, XC - 29.3, XC - 24, yc_, zc_, 6), "hw", COL["hw"], "x", "M8x60 spool axle bolt (hex head left)", SGP)
    add("nut_adjust", tube_x(14.4, 8.0, XC + 24, XC + 30.5, yc_, zc_, 6), "hw", COL["hw"], "x", "M8 nylon-lock nut (axle, right)", SGP)
    add("felt_spool", tube_x(18.0, 8.4, XC - 18, XC - 16, yc_, zc_, 32) , "hw", "#868e96", "x", "felt drag washer (left)", SGP)
    add("washer_spool", tube_x(18.0, 8.4, XC + 16, XC + 18, yc_, zc_, 32), "hw", "#adb5bd", "x", "M8 plain washer (right)", SGP)
    for i_, (xx_, yy_) in enumerate(B.CRADLE_SCREWS):
        add("cscrew_f%d" % i_, cyl_z(1.5, PL_Z1 - 5, PL_Z1 + 6, xx_, yy_, 16) + cyl_z(2.85, PL_Z1 + 6, PL_Z1 + 9, xx_, yy_, 16), "hw", COL["hw"], "x", "M3x14 cradle screw (down into the saddle plate)", SGP)
    for i_, xx_ in enumerate(B.CRADLE_TIE_X):
        add("ctie_f%d" % i_, cyl_y(1.5, H_Y0, H_Y1 + 5.0, xx_, B.CRADLE_TIE_Z) + cyl_y(2.85, H_Y0 - 3.0, H_Y0, xx_, B.CRADLE_TIE_Z), "hw", COL["hw"], "x", "M3x16 cradle tie screw (hanger front into the cradle foot)", SGP)
    add("pul_F3", cyl_x(2*F_R, XC-F_W/2, XC+F_W/2, F3_Y, F3_Z, 48) - cyl_x(3.0, XC-3, XC+3, F3_Y, F3_Z, 24), "hw", "#e9ecef", "x", "F3 623 V-groove pulley (above the guide)", G)
    add("bolt_F3", cyl_x(3.0, XC-10.0, XC+2.4, F3_Y, F3_Z, 24) + cyl_x(5.5, XC-11.5, XC-10.0, F3_Y, F3_Z, 24), "hw", COL["hw"], "x", "M3x16 F3 axle bolt (cantilever)", G)
    add("nut_F3", tube_x(6.0, 3.0, XC+2.4, XC+4.6, F3_Y, F3_Z, 6), "hw", COL["hw"], "x", "M3 nut (F3)", G)
    # take-up
    import takeup34 as TK
    for nm, (man_, kind_, col_, lab_) in TK.items().items():
        col_ = COL.get(col_, col_)
        add(nm, man_, kind_, col_, "x", lab_, G)
    # wires
    P_top = (YW, G_LEDGE_Z + HEX_H + TH)
    stat, span, carr = wire_polys(XC)
    add("wire_sup_carr", poly3(carr), "wire", COL["wire"], "x", "28 AWG supply wire: carriage spool, straight run to F3, wrap, plumb drop", SGP)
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
    add("p16", B.build_16(), "print", COL["print_"], "", "r3_16 resistor hold-down clip (bolts into bar_Rr top T-slot, side-slot hooks)", IE, "r3_16")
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
 ("beam","railX"),("p08f","bolt_spool"),("p08f","nut_adjust"),("p08f","felt_spool"),("p08f","washer_spool"),("bolt_spool","spool_supply"),("bolt_spool","felt_spool"),("bolt_spool","washer_spool"),("bolt_spool","nut_adjust"),("spool_supply","felt_spool"),("spool_supply","washer_spool"),("nut_adjust","washer_spool"),("cscrew_f0","p08"),("cscrew_f1","p08"),("cscrew_f0","p08f"),("cscrew_f1","p08f"),("ctie_f0","p08f"),("ctie_f1","p08f"),("ctie_f0","p08"),("ctie_f1","p08"),("p08","p08f"),("cbscrew0","cbnut0"),("cbscrew1","cbnut1"),("cbscrew0","crossbar"),("cbscrew1","crossbar"),("clamp0","cjack0"),("clamp1","cjack1"),("lb_standoffs","p13"),("pb_standoffs","p11"),("box_ear_spacers","p11"),("box_ear_spacers","p13"),("box_ear_screws","p11"),("box_ear_screws","p13"),("res50w","bar_Rr"),("box_ear_screws","col_L"),("box_ear_screws","col_R"),("res_tnuts","bar_Rr"),("p16","res50w"),("p16","bar_Rr"),("p16","res_screws"),("p16","bar_L"),("res_tnuts","res50w"),("res_tnuts","res_screws"),("box_ear_spacers","col_L"),("box_ear_spacers","col_R"),("box_ear_screws","box_ear_spacers"),("res50w","res_screws"),("res_screws","bar_Rr"),
]}
