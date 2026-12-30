"""Rev 2 + wire-feed scene (global frame). Replaces old p08/p09/ceramic/wires/p10 placement, adds 08b/09b/09d, hardware, wires."""
import sys, math
sys.path.insert(0, "project files")
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection
import scene_rev2 as sr
from scene_rev2 import Item, tom, fromm, box, cyl, mat, place, load_stl, COL, STL_R2
import build_wirefeed as wf
from build_wirefeed import *
from scene_rev2 import box, cyl, Item, tom, fromm, mat, place, load_stl

def Rz(deg):
    return sr.Rz(deg)
def Ry(deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    T = np.eye(4); T[:3,:3] = [[c,0,s],[0,1,0],[-s,0,c]]; return T
def Tt(x, y, z):
    T = np.eye(4); T[:3,3] = [x,y,z]; return T

def local_part(fn):
    tm = to_tm(fn()); tm.apply_translation([XC, 0, 0]); return tm

def tube_x(d_out, d_in, x0, x1, y, z):
    m = cyl(d_out, (x0,y,z), (x1,y,z), 64)
    if d_in > 0:
        h = cyl(d_in, (x0-1,y,z), (x1+1,y,z), 64)
        m = fromm(tom(m) - tom(h))
    return m

def tangent_pt(P, C, R, side):
    """tangent point on circle C,R from external point P (2D). side=+1/-1 picks one of two."""
    P = np.array(P, float); C = np.array(C, float)
    d = C - P; L = np.hypot(*d); a = math.asin(R / L); base = math.atan2(d[1], d[0])
    ang = base + side * a
    t = math.sqrt(L*L - R*R)
    return P + t * np.array([math.cos(ang), math.sin(ang)])

def seg(p0, p1, d=0.32, x=XC):
    return cyl(d, (x, p0[0], p0[1]), (x, p1[0], p1[1]), 12)

C_Y_NOM = YW - 63.0           # wire at the blank centre (local Y 63)
def build(c_x=165.0, c_y=C_Y_NOM, blank=(80.0, 80.0, 50.0)):
    S, p = sr.build(c_x=c_x, c_y=c_y)
    for k in ("p07", "p08", "p09", "pulley_ceramic", "wire_cut", "wire_ret", "p10", "blank"):
        S.pop(k, None)
    def add(name, tm, kind, color, label=None, stl=None):
        S[name] = Item(name, tm, kind, color, label or name, stl)
    PRINT = COL["print_"]

    def carr_part(fn):
        tm = to_tm(fn()); tm.apply_translation([c_x, c_y, 0]); return tm
    add("p07",  carr_part(build_07),  "print", PRINT, "07 carriage bracket + nut flange + link", "07")
    add("p07b", carr_part(build_07b), "print", PRINT, "07b dipper stem plate", "07b")
    add("p07c", carr_part(build_07c), "print", PRINT, "07c blank clamp frame", "07c")
    add("p08",  local_part(build_08),  "print", PRINT, "08 upper MK8 nozzle holder + guide nozzle boss", "08")
    add("p08b", local_part(build_08b), "print", "#d9480f", "08b supply spool yoke + drag", "08b")
    add("p09",  local_part(build_09),  "print", PRINT, "09 lower 90deg J-arm", "09")

    # rotational printed parts: axis along X
    def rot_part(fn, zcen, rotdeg, pos):
        tm = to_tm(fn()); tm.apply_translation([0, 0, -zcen]); tm.apply_transform(Ry(rotdeg)); tm.apply_translation(pos); return tm
    add("p09b", rot_part(build_09b, PUL_W/2, 90, (XC, Y_PUL_R, Z_PUL_R)), "print", "#e8590c", "09b ABS return pulley", "09b")
    fl = to_tm(build_09d())
    a = fl.copy(); a.apply_transform(Ry(90)); a.apply_translation([XC - 5.3, Y_BRG_F, Z_BRG_F])
    b = fl.copy(); b.apply_transform(Ry(-90)); b.apply_translation([XC + 5.3, Y_BRG_F, Z_BRG_F])
    add("p09d_A", a, "print", "#e8590c", "09d retainer flange (-X)", "09d")
    add("p09d_B", b, "print", "#e8590c", "09d retainer flange (+X)", "09d")

    # plate 10 mirrored so motor sits in front of the column (long side toward -Y); STL itself unchanged
    R10 = mat([(0, -1, 0), (0, 0, 1), (-1, 0, 0)])
    add("p10", place(load_stl(STL_R2 + "10_worm_motor_2020_mount_x1.stl"), R10, (XC - 10, 296.5, 205.0)), "print", PRINT, "10 worm motor mount (on hold)", "10")
    TK_Y, TK_Z, TK_R = 264.5, 227.5, 14.0
    add("motor_take", box(XC-53, XC-15, TK_Y-18, TK_Y+18, TK_Z-18, TK_Z+18), "motor", COL["motor"], "12 V worm gearmotor (visual)")
    add("shaft_take", cyl(6, (XC-15, TK_Y, TK_Z), (XC+3, TK_Y, TK_Z), 32), "hw", COL["hw"], "motor shaft")
    add("spool_take", tube_x(2*TK_R, 6.0, XC-9.5, XC+2.5, TK_Y, TK_Z), "hw", "#4dabf7", "take-up spool (isolated plastic)")

    # ---- front ceramic bearing, bolt, nut ----
    add("brg_front", tube_x(BRG_D, 8.0, XC-3.5, XC+3.5, Y_BRG_F, Z_BRG_F), "hw", "#e9ecef", "608-2RS ceramic bearing")
    add("bolt_front", cyl(8, (XC-10, Y_BRG_F, Z_BRG_F), (XC+11.8, Y_BRG_F, Z_BRG_F), 32), "hw", COL["hw"], "M8x25 bolt (front)")
    add("bolthead_front", cyl(13, (XC-15.3, Y_BRG_F, Z_BRG_F), (XC-10, Y_BRG_F, Z_BRG_F), 6), "hw", COL["hw"], "bolt head")
    add("nut_front", tube_x(14.4, 8.0, XC+5.3, XC+11.8, Y_BRG_F, Z_BRG_F), "hw", COL["hw"], "M8 nut")
    add("bolt_rear", cyl(8, (XC-10, Y_PUL_R, Z_PUL_R), (XC+11.8, Y_PUL_R, Z_PUL_R), 32), "hw", COL["hw"], "M8x25 bolt (rear)")
    add("bolthead_rear", cyl(13, (XC-15.3, Y_PUL_R, Z_PUL_R), (XC-10, Y_PUL_R, Z_PUL_R), 6), "hw", COL["hw"], "bolt head")
    add("nut_rear", tube_x(14.4, 8.0, XC+5.3, XC+11.8, Y_PUL_R, Z_PUL_R), "hw", COL["hw"], "M8 nut")

    # ---- nozzles, power-feed stack ----
    TH = 6.0
    def nozzle(zledge, name):
        cone = Manifold.cylinder(TIP_L, 0.5, 3.0, 48).translate([XC, YW, zledge - TIP_L])
        hexm = hexprism_z(HEX_AF, zledge, zledge + HEX_H, XC, YW)
        thr = Manifold.cylinder(TH, 3.0, 3.0, 48).translate([XC, YW, zledge + HEX_H])
        add(name, fromm(cone + hexm + thr), "hw", "#e6b800", name)
    nozzle(LEDGE_Z, "nozzle_power")
    nozzle(G_LEDGE_Z, "nozzle_guide")
    zt = LEDGE_Z + HEX_H
    ring = fromm(tom(cyl(13, (XC, YW, zt), (XC, YW, zt + 0.8), 48)) - tom(cyl(6.2, (XC, YW, zt-1), (XC, YW, zt + 2), 48)))
    add("ring_terminal", ring, "hw", "#212529", "black 18 AWG ring terminal (-)")
    add("washer_m6", fromm(tom(cyl(12.0, (XC, YW, zt+0.8), (XC, YW, zt+2.4), 48)) - tom(cyl(6.4, (XC, YW, zt), (XC, YW, zt+3), 48))), "hw", COL["hw"], "M6 washer")
    add("nut_m6", fromm(tom(cyl(11.5, (XC, YW, zt+2.4), (XC, YW, zt+5.6), 6)) - tom(cyl(6.0, (XC, YW, zt), (XC, YW, zt+6), 48))), "hw", COL["hw"], "M6 thin nut")
    add("lead_black", cyl(3.2, (XC+6.3, YW, zt+1.9), (XC+70, YW, zt+1.9), 16), "wire", "#212529", "black 18 AWG lead")

    # ---- supply spool + axle ----
    ax0 = XC + YOKE_X0 - CHEEK_T - 5.3; ax1 = XC + YOKE_X1 + CHEEK_T + 1.6 + 6.5
    spool = (tom(cyl(SP_FL_D, (XC-SP_W/2, SP_Y, SP_Z), (XC-SP_W/2+2, SP_Y, SP_Z), 96)) + tom(cyl(SP_FL_D, (XC+SP_W/2-2, SP_Y, SP_Z), (XC+SP_W/2, SP_Y, SP_Z), 96))
             + tom(cyl(SP_BARREL_D, (XC-SP_W/2, SP_Y, SP_Z), (XC+SP_W/2, SP_Y, SP_Z), 96)))
    spool = spool - tom(cyl(SP_BORE, (XC-SP_W/2-1, SP_Y, SP_Z), (XC+SP_W/2+1, SP_Y, SP_Z), 48))
    add("spool_supply", fromm(spool), "hw", "#ffa94d", "28 AWG supply spool (assumed 48x32, bore 10)")
    add("bolt_spool", cyl(8, (ax0 + 5.3, SP_Y, SP_Z), (ax1, SP_Y, SP_Z), 32), "hw", COL["hw"], "M8x65 axle bolt")
    add("bolthead_spool", cyl(13, (ax0, SP_Y, SP_Z), (ax0 + 5.3, SP_Y, SP_Z), 6), "hw", COL["hw"], "axle bolt head")
    nz = XC + YOKE_X1 - SP_NUT - 0.15
    add("nut_adjust", tube_x(14.4, 8.0, nz, nz + SP_NUT, SP_Y, SP_Z), "hw", "#fcc419", "drag adjuster nut")
    add("nut_lock", tube_x(14.4, 8.0, XC + YOKE_X1 + CHEEK_T + 1.6, ax1, SP_Y, SP_Z), "hw", COL["hw"], "lock nut")

    # ---- wires ----
    P_top = (YW, G_LEDGE_Z + HEX_H + TH)                    # supply wire leaves guide nozzle top
    Rw = 18.0
    cands = [tangent_pt(P_top, (SP_Y, SP_Z), Rw, s) for s in (+1, -1)]
    T1 = min(cands, key=lambda q: abs(q[0] - YW))
    add("wire_supply", seg(P_top, tuple(T1)), "wire", COL["wire"], "28 AWG supply wire")
    add("wire_cut", seg(P_top, (YW, Z_BRG_F)), "wire", COL["wire"], "cutting wire (plumb)")
    # arcs
    def arc(cy, cz, R, a0, a1, n=14):
        pts = [(cy + R*math.cos(math.radians(a)), cz + R*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
        return pts
    pts_f = arc(Y_BRG_F, Z_BRG_F, R_WIRE_BRG, 180, 270)
    pts_r = arc(Y_PUL_R, Z_PUL_R, R_WIRE_PUL, 270, 360)
    poly = pts_f + pts_r + [(Y_RET, FAIR_Z0 + 7.0)]
    m = None
    for i in range(len(poly)-1):
        s = tom(seg(poly[i], poly[i+1], 0.32))
        m = s if m is None else m + s
    add("wire_return", fromm(m), "wire", COL["wire_ret"], "spent wire (under-pass + vertical)")
    P2 = (Y_RET, ARCH_Z1 + 2.0)
    T2 = tangent_pt(P2, (TK_Y, TK_Z), TK_R, +1)
    add("wire_to_take", fromm(tom(seg((Y_RET, FAIR_Z0 + 7.0), P2)) + tom(seg(P2, tuple(T2)))), "wire", COL["wire_ret"], "spent wire to take-up")

    # ---- workpiece blank in the 07c pocket: X centred on c_x, local Y centred on 63, Z from the pad tops ----
    bw, bd, bt = blank
    yc = 0.5 * (POCK_Y0 + POCK_Y1)
    add("blank", box(c_x - bw/2, c_x + bw/2, c_y + yc - bd/2, c_y + yc + bd/2, BLANK_Z0, BLANK_Z0 + bt), "blank", COL["blank"], f"blank {bw:.0f}x{bd:.0f}x{bt:.0f}")
    S_info = dict(T1=T1, T2=T2, P_top=P_top, P2=P2, TK=(TK_Y, TK_Z, TK_R))
    p.update(S_info)
    return S, p
