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

def build(variant="plate"):
    S = {}
    def add(name, man, kind, color, grp, label=None, ui=None, stl=None):
        S[name] = Item(name, man, kind, color, grp, label, ui, stl)
    cy = B.CY0
    # ---------------- base frame ----------------
    for n, b in dict(bar_L=(0,20,0,300), bar_R=(320,340,0,300), bar_F=(20,320,0,20), bar_Rr=(20,320,280,300)).items():
        add(n, box(b[0], b[1], b[2], b[3], 0, 20), "bar", COL["bar"], "", "2020 " + n[4:] + " 300 (uncut)", "Frame")
    for nm, (rot, tx, ty) in dict(FL=(0, 0, 0), FR=(90, 340, 0), RR=(180, 340, 300), RL=(270, 0, 300)).items():
        tmq = sr.place(sr.load_stl(sr.STL_R1 + "01_2020_corner_plate_x8.stl"), sr.Rz(rot), (tx, ty, -5.0))
        add("plate01_" + nm, from_tm(tmq), "plate", COL["plate"], "", "01 corner plate " + nm, "Frame", "01")
    # ---------------- tank (Rev 2 exact) ----------------
    S2, _ = sr.build()
    for n in ("tank", "tank_rim", "tank_cradle"):
        add(n, from_tm(S2[n].tm), "tank", S2[n].color, "", S2[n].label, "Tank & Water")
    # ---------------- Y axis (left) ----------------
    xL = 10.0
    add("railY", box(xL-6, xL+6, 0, 300, 20, 28), "rail", COL["rail"], "", "MGN12H rail 300 uncut (Y)", "Frame")
    add("carY", box(xL-13.5, xL+13.5, cy-22.7, cy+22.7, 23, 33), "carr", COL["carr"], "y", "MGN12H block (Y)", "Dual-Supported Y 3-Sided U-Table + Clamps")
    m03 = sr.unprint("03_nema17_end_mount_x2.stl", [[0,1,0],[0,0,1],[1,0,0]], [0,0,12])
    m04 = sr.unprint("04_608zz_end_block_x2.stl", [[0,-1,0],[0,0,1],[-1,0,0]], [0,0,313])
    add("p03_Y", from_tm(sr.place(m03, sr.Rz(90), (xL, 0, 0))), "print", COL["print_"], "", "03 NEMA17 mount (Y)", "Frame", "03")
    add("p04_Y", from_tm(sr.place(m04, sr.Rz(90), (xL, 0, 0))), "print", COL["print_"], "", "04 608ZZ block (Y)", "Frame", "04")
    add("motY", box(xL-21.15, xL+21.15, -52, -12, SHAFT_Z-21.15, SHAFT_Z+21.15), "motor", COL["motor"], "", "NEMA17 (Y)", "Frame")
    add("shaftY", cyl_y(5, -12, 12, xL, SHAFT_Z), "hw", COL["hw"], "", "shaft (Y)", "Frame")
    add("coupY", cyl_y(19, -2, 23, xL, SHAFT_Z), "hw", COL["hw"], "", "5-8 coupler (Y)", "Frame")
    add("screwY", cyl_y(8, 13, 313, xL, SHAFT_Z), "hw", COL["hw"], "", "Tr8x2 300 (Y)", "Frame")
    add("brgY", tube_y(22, 8, 302.5, 309.5, xL, SHAFT_Z), "hw", COL["hw"], "", "608ZZ (Y)", "Frame")
    # ---------------- X beam (fixed bridge) on 2 posts ----------------
    add("beam", box(BX0, BX1, YB-10, YB+10, ZB0, ZB1), "bar", COL["bar"], "", "2020 X beam 300 (fixed bridge)", "Frame")
    add("railX", box(BX0, BX1, YB-6, YB+6, ZB1, ZB1+8), "rail", COL["rail"], "", "MGN12H rail 300 uncut (X)", "Frame")
    add("carX", box(XC-22.7, XC+22.7, YB-13.5, YB+13.5, ZB1+3, ZB1+13), "carr", COL["carr"], "x", "MGN12H block (X)", "Moving-X Wire C-Frame")
    add("p03_X", from_tm(sr.place(m03, None, (BX0, YB, ZB0))), "print", COL["print_"], "", "03 NEMA17 mount (X)", "Frame", "03")
    add("p04_X", from_tm(sr.place(m04, None, (BX0, YB, ZB0))), "print", COL["print_"], "", "04 608ZZ block (X)", "Frame", "04")
    zs = ZB1 + 25.0
    add("motX", box(BX0-52, BX0-12, YB-21.15, YB+21.15, zs-21.15, zs+21.15), "motor", COL["motor"], "", "NEMA17 (X)", "Frame")
    add("shaftX", cyl_x(5, BX0-12, BX0+12, YB, zs), "hw", COL["hw"], "", "shaft (X)", "Frame")
    add("coupX", cyl_x(19, BX0-2, BX0+23, YB, zs), "hw", COL["hw"], "", "5-8 coupler (X)", "Frame")
    add("screwX", cyl_x(8, BX0+13, BX0+313, YB, zs), "hw", COL["hw"], "", "Tr8x2 300 (X)", "Frame")
    add("brgX", tube_x(22, 8, BX0+302.5, BX0+309.5, YB, zs), "hw", COL["hw"], "", "608ZZ (X)", "Frame")
    add("post_L", B.build_post("L"), "print", COL["post"], "", "r3_01 beam post (L)", "Frame", "r3_01")
    add("post_R", B.build_post("R"), "print", COL["post"], "", "r3_01 beam post (R)", "Frame", "r3_01")
    # ---------------- electronics (Rev 2 boxes 11-14 on stand-off strips behind the beam) ----------------
    add("strip_a", B.build_strip(75.0, 165.0), "print", COL["post"], "", "r3_02a stand-off strip", "Electronics Boxes", "r3_02a")
    add("strip_b", B.build_strip(170.0, 270.0), "print", COL["post"], "", "r3_02b stand-off strip", "Electronics Boxes", "r3_02b")
    R_box = sr.mat([(-1,0,0),(0,0,1),(0,1,0)]); R_lid = sr.mat([(1,0,0),(0,0,1),(0,-1,0)])
    m13 = sr.unprint("13_logic_board_tjoint_box_base_x1.stl", np.eye(3), [0,0,0]); m14 = sr.unprint("14_logic_board_tjoint_box_lid_x1.stl", np.eye(3), [0,0,0])
    m11 = sr.unprint("11_power_board_vertical_box_base_x1.stl", np.eye(3), [0,0,0]); m12 = sr.unprint("12_power_board_vertical_box_lid_x1.stl", np.eye(3), [0,0,0])
    add("p13", from_tm(sr.place(m13, R_box, (120.0, 310.0, 138.0))), "print", COL["box_l"], "", "13 logic box base", "Electronics Boxes", "13")
    add("p14", from_tm(sr.place(m14, R_lid, (120.0, 310.0+33.0+3.0, 138.0))), "print", COL["box_l"], "", "14 logic box lid", "Electronics Boxes", "14")
    add("p11", from_tm(sr.place(m11, R_box, (219.6, 310.0, 138.0))), "print", COL["box_p"], "", "11 power box base", "Electronics Boxes", "11")
    add("p12", from_tm(sr.place(m12, R_lid, (219.6, 310.0+47.0+3.0, 138.0))), "print", COL["box_p"], "", "12 power box lid", "Electronics Boxes", "12")
    # ---------------- table group (moves in Y) ----------------
    G = "Dual-Supported Y 3-Sided U-Table + Clamps"
    add("p05", B.build_05(), "print", COL["yfeed"], "y", "r3_05 left riser + bridge", G, "r3_05")
    add("p05b", B.build_05b(), "print", COL["yfeed"], "y", "r3_05b Y nut tower", G, "r3_05b")
    add("nutY_flange", tube_y(22, 8.4, cy-6.5, cy-3, xL, SHAFT_Z), "hw", COL["hw"], "y", "Tr8x2 nut flange (Y)", G)
    add("nutY_body", tube_y(10, 8.4, cy-18, cy-6.5, xL, SHAFT_Z), "hw", COL["hw"], "y", "Tr8x2 nut body (Y)", G)
    add("p06", B.build_06(), "print", COL["yfeed"], "y", "r3_06 right roller yoke + riser + bridge", G, "r3_06")
    for i, dy in enumerate((-20.0, 20.0)):
        add(f"rollR{i}", tube_x(22, 8, 326.5, 333.5, cy+dy, 31.0), "hw", COL["hw"], "y", "608ZZ roller on bar_R", G)
        add(f"rboltR{i}", cyl_x(8, 307.5, 353.7, cy+dy, 31.0), "hw", COL["hw"], "y", "M8x46 roller bolt", G)
        add(f"rboltHR{i}", cyl_x(13, 307.5, 312.8, cy+dy, 31.0, 6), "hw", COL["hw"], "y", "bolt head", G)
        add(f"rnutR{i}", tube_x(14.4, 8, 347.2, 353.7, cy+dy, 31.0, 6), "hw", COL["hw"], "y", "M8 nut", G)
        add(f"rspcI{i}", tube_x(12, 8.4, 319.4, 326.5, cy+dy, 31.0), "hw", COL["hw"], "y", "spacer", G)
        add(f"rspcO{i}", tube_x(12, 8.4, 333.5, 340.6, cy+dy, 31.0), "hw", COL["hw"], "y", "spacer", G)
    add("utable", B.build_07(), "print", COL["table"], "y", "r3_07 stationary U table (3 sides)", G, "r3_07")
    yt = YT_NOM
    if variant == "plate":
        t = 20.0
        for i, xc in enumerate((62.0, 254.0)):
            add(f"clamp{i}", B.build_07b().translate([xc, yt - 0.5, 41.0 + t]), "print", COL["table"], "y", "r3_07b strap clamp", G, "r3_07b")
            add(f"cscrew{i}", cyl_z(3, 36.4, 67 + 0.0, xc, yt + 7.0) + cyl_z(6, 67, 69, xc, yt + 7.0), "hw", COL["hw"], "y", "M3 clamp screw", G)
            add(f"cnut{i}", (hexprism_z(5.5, 34.0, 36.4, 0, 0).rotate([0,0,30]).translate([xc, yt + 7.0, 0])) - cyl_z(3.0, 33, 38, xc, yt + 7.0), "hw", COL["hw"], "y", "M3 T-nut", G)
            add(f"cjack{i}", cyl_z(3, 41.0, 41.0 + t + 3.0, xc, yt + 1.0), "hw", COL["hw"], "y", "M3 jack screw", G)
        add("blank", box(59, 271, yt + PART_EDGE, yt + PART_EDGE + D_CUT, 41, 41 + t), "blank", COL["blank"], "y", "steel blank 212x82x20", "Workpiece")
        add("lead_red", seg((yt + 7.0, 70.0), (yt + 7.0, 110.0), 3.2, x=110.0), "wire", "#e03131", "y", "red 18 AWG lead (+) on clamp screw", G)
    else:
        add("crossbar", B.build_07c().translate([0, yt + 10, 41.0]), "print", COL["table"], "y", "r3_07c small-part crossbar", G, "r3_07c")
        add("blank", box(135, 195, yt + 24, yt + 64, 49, 64), "blank", COL["blank"], "y", "small blank 60x40x15", "Workpiece")
    # ---------------- moving C-frame (X group) ----------------
    G = "Moving-X Wire C-Frame"
    add("p08", B.build_08(), "print", COL["cframe"], "x", "r3_08 saddle + hanger plate", G, "r3_08")
    add("p08d", B.build_08d(), "print", COL["cframe"], "x", "r3_08d upper arm", G, "r3_08d")
    add("p08e", B.build_08e(), "print", COL["cframe"], "x", "r3_08e X nut tower", G, "r3_08e")
    add("p08b", B.build_08b(), "print", COL["cframe"], "x", "r3_08b supply spool yoke", G, "r3_08b")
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
    lead_h = from_tm(trimesh.creation.cylinder(radius=1.6, segment=[[XC+6.3, YW, zt+1.9], [XC+14, YW, zt+1.9]], sections=16))
    lead_v = from_tm(trimesh.creation.cylinder(radius=1.6, segment=[[XC+14, YW, zt+1.9], [XC+14, YW, 176.0]], sections=16))
    add("lead_black", lead_h + lead_v, "wire", "#212529", "x", "black 18 AWG lead (-) to nozzle", G)
    # supply spool, axle
    ax0 = XC + YOKE_X0 - CHEEK_T - 5.3; ax1 = XC + YOKE_X1 + CHEEK_T + 1.6 + 6.5
    spool = (cyl_x(SP_FL_D, XC-SP_W/2, XC-SP_W/2+2, SP_Y, SP_Z) + cyl_x(SP_FL_D, XC+SP_W/2-2, XC+SP_W/2, SP_Y, SP_Z) + cyl_x(SP_BARREL_D, XC-SP_W/2, XC+SP_W/2, SP_Y, SP_Z)) - cyl_x(SP_BORE, XC-SP_W/2-1, XC+SP_W/2+1, SP_Y, SP_Z, 48)
    add("spool_supply", spool, "hw", "#ffa94d", "x", "28 AWG supply spool (assumed 48x32, bore 10)", G)
    add("bolt_spool", cyl_x(8, ax0+5.3, ax1, SP_Y, SP_Z), "hw", COL["hw"], "x", "M8x65 axle bolt", G)
    add("bolthead_spool", cyl_x(13, ax0, ax0+5.3, SP_Y, SP_Z, 6), "hw", COL["hw"], "x", "axle bolt head", G)
    nz = XC + YOKE_X1 - SP_NUT - 0.15
    add("nut_adjust", tube_x(14.4, 8.0, nz, nz+SP_NUT, SP_Y, SP_Z, 6), "hw", "#fcc419", "x", "drag adjuster nut", G)
    add("nut_lock", tube_x(14.4, 8.0, XC+YOKE_X1+CHEEK_T+1.6, ax1, SP_Y, SP_Z, 6), "hw", COL["hw"], "x", "lock nut", G)
    # take-up
    add("motor_take", box(XC-53, XC-15, TK_Y-18, TK_Y+18, TK_Z-18, TK_Z+18), "motor", COL["motor"], "x", "12 V worm gearmotor (visual)", G)
    add("shaft_take", cyl_x(6, XC-15, XC+3, TK_Y, TK_Z, 32), "hw", COL["hw"], "x", "motor shaft", G)
    add("spool_take", tube_x(2*TK_R, 6.0, XC-9.5, XC+2.5, TK_Y, TK_Z), "hw", "#4dabf7", "x", "take-up spool (isolated plastic)", G)
    # wires
    P_top = (YW, G_LEDGE_Z + HEX_H + TH)
    cands = [tangent_pt(P_top, (SP_Y, SP_Z), 18.0, s) for s in (+1, -1)]
    T1 = min(cands, key=lambda q: abs(q[0] - YW))
    add("wire_supply", seg(P_top, T1, 0.8), "wire", COL["wire"], "x", "28 AWG supply wire", G)
    add("wire_cut", seg(P_top, (YW, Z_BRG_F), 0.8), "wire", COL["wire"], "x", "cutting wire (plumb)", G)
    def arc(cy_, cz_, R, a0, a1, n=14):
        return [(cy_ + R*math.cos(math.radians(a)), cz_ + R*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
    poly = arc(Y_BRG_F, Z_BRG_F, R_WIRE_BRG, 180, 270) + arc(Y_PUL_R, Z_PUL_R, R_WIRE_PUL, 270, 360) + [(Y_RET, ARCH_Z0 + 7.0), (Y_RET, TK_Z)]
    ret = None
    for i in range(len(poly)-1):
        s_ = seg(poly[i], poly[i+1], 0.64); ret = s_ if ret is None else ret + s_
    add("wire_return", ret, "wire", COL["wire_ret"], "x", "spent wire (under-pass, stem, take-up)", G)
    S["_meta"] = dict(P_top=P_top, T1=T1, zt=zt, TK=(TK_Y, TK_Z, TK_R))
    return S

MOVE_X = ("x",); 
def shifted(it, xw, yt):
    dx = (xw - XC) if it.grp == "x" else 0.0
    dy = (yt - YT_NOM) if it.grp == "y" else 0.0
    return it.man.translate([dx, dy, 0.0]) if (dx or dy) else it.man

MATED = {frozenset(p) for p in [
 ("motY","shaftY"),("shaftY","coupY"),("coupY","screwY"),("screwY","brgY"),("brgY","p04_Y"),
 ("motX","shaftX"),("shaftX","coupX"),("coupX","screwX"),("screwX","brgX"),("brgX","p04_X"),
 ("railY","carY"),("railX","carX"),("tank","tank_rim"),("tank","tank_cradle"),("tank_rim","tank_cradle"),
 ("beam","railX"),("clamp0","cjack0"),("clamp1","cjack1"),
]}
