"""Rev 3.1 cable routing. Same maths is mirrored in the Page (JS): nodes -> bow segments -> rounded corners -> tube strands.
node = [x, y, z, att, L, hx, hy, hz]; att 's' static, 'x' moves with the wire C-frame (dx), 'y' moves with the U-table (dy).
If L > 0 the segment from the previous node to this node is a slack bow of fixed cable length L (parabolic bow in the plane of the chord,
horizontal direction hint (hx, hy, hz) projected perpendicular to the chord)."""
import math, sys
import numpy as np
sys.path.insert(0, "project files")
from r3_lib import *

BOWN = 24
PBOX = dict(x0=159.8, x1=259.9, y0=350.0, y1=397.0, z0=96.2, z1=179.8)   # r3_11 power box envelope
LBOX_X1 = 149.8                                                          # r3_13 logic box right wall
S_ANCH = (276.0, 300.0, 112.0)                                           # static split point of the spark leads (right of post_R, under the beam)
NZ_TOP = 176.0
Z_BOW = 122.0   # bow height: 2.6 mm over p06 (Z 118), under the supply spool flange (Z 126)
GATE_Z, GATE_Y = 108.0, 366.0

# ---------------- Rev 3.2 internal wiring ----------------
KT = 48.0 * math.pi / 180.0
def yc_x(X, e):
    """Power box +X comb slot (wedge, 48 deg): wire centreline Y at X (in 240.6..251.4), clear of the tooth underside by 0.4 mm"""
    return 378.0 - math.tan(KT) * (X - 240.6) - (e + 0.4) / math.cos(KT)
def exit_x(e, Z, Yup, Xup=254.0):
    """slot mouth on the +X end of the Power box, then straight out along the slot line to the lane at Xup, then up to Yup"""
    return [[251.4, yc_x(251.4, e), Z, "s"], [Xup, yc_x(Xup, e), Z, "s"], [Xup, Yup, Z, "s"]]
def exit_z(e, X, Yup, Zx=177.2):
    """slot mouth on the +Z end of the Logic box, then along the slot line to Zx, then up in Y to Yup"""
    return [[X, yc_z(174.8, e), 174.8, "s"], [X, yc_z(Zx, e), Zx, "s"], [X, Yup, Zx, "s"]]
def yc_z(Z, e):
    """Logic box +Z comb slot: wire centreline Y at Z (in 164..174.8)"""
    return 378.0 - math.tan(KT) * (Z - 164.0) - (e + 0.4) / math.cos(KT)
YP = 377.6          # wire plane above the terminals in the DESIGN frame (terminal screws top out at Y 375.4)
DX, DY, DZ = BOX_SHIFT   # Rev 3.3b: boxes were lowered / moved flush onto the beam rear face
YPN = YP + DY       # 367.6 wire plane in world coordinates
def B(x, y, z): return [x + DX, y + DY, z + DZ, "s"]   # box-frame point -> world
PIN_X_P, PIN_X_L = 229.75, None
def pin(x, z): return [x + DX, 375.4 + DY, z + DZ, "s"]
def stub(n, desc, col, r, a, b):
    return dict(n=n, desc=desc, cols=[col], r=r, off=0.0, pitch=0.0, R=1.0, nodes=[a, b])

X_P = 179.45                      # Power Board pad column (pins on X 179.45)
RESB = (RES_C[0] + 33.0 * math.cos(math.radians(RES_TH)), RES_C[1] + 33.0 * math.sin(math.radians(RES_TH)))     # lug +x (front, X 189.1 Y 314.4)
RESA = (RES_C[0] - 33.0 * math.cos(math.radians(RES_TH)), RES_C[1] - 33.0 * math.sin(math.radians(RES_TH)))     # lug -x (rear, X 130.9 Y 345.6)
Z_LUG = RES_C[2] + 8.0            # lug top = ring terminal plane
SP_Y = 386.0                      # spark pair plane inside the Power box (above the YP plane of the signal wires)
SP_X = 172.2                      # spark exit slot on the bottom wall of the Power box
WYS, WZP, WZG = 436.0, -0.75, 10.25        # Wago split plane Y, port axes of the +12 V and GND nuts
WZS = 0.5 * (WZP + WZG)
Z_SP = 74.0                       # spark run under the lowered Power box (box bottom Z 84.7), between the column bolt-head key paths (Z 68 / 80)

def elec_cables():
    C = []
    # ---- Power Board stubs: pin -> pair centre (plane Y = YP). Pins: tpsu 115.96 (HV in) / 121.04 (GND); tsense 128.96 (+) / 134.04 (-); tgate 141.96 (GND) / 147.04 (G); tspark 154.96 (+HV) / 160.04 (drain) ----
    C += [stub("st_psu_hv", "resistor lug lead into Power Board HV-in pad", "#f06595", 1.0, pin(X_P, 115.96), B(X_P, YP, 118.5)),
          stub("st_psu_gnd", "DROK - lead into Power Board GND pad", "#212529", 1.0, pin(X_P, 121.04), B(X_P, YP, 118.5)),
          stub("st_sense_a", "sense lead (+) on the Power Board sense pad", "#15aabf", 0.4, pin(X_P, 128.96), B(X_P, YP, 131.5)),
          stub("st_sense_b", "sense lead (-) on the Power Board sense pad", "#0b7285", 0.4, pin(X_P, 134.04), B(X_P, YP, 131.5)),
          stub("st_gate_s", "gate return to IRFP250N source/GND", "#f1f3f5", 0.5, pin(X_P, 141.96), B(X_P, YP, 144.5)),
          stub("st_gate_g", "gate drive to IRFP250N gate", "#fcc419", 0.5, pin(X_P, 147.04), B(X_P, YP, 144.5)),
          stub("st_spark_red", "spark + (red) from the Power Board spark pad", "#e03131", 1.0, pin(X_P, 154.96), B(X_P, YP, 157.5)),
          stub("st_spark_blk", "spark - (black) from the IRFP250N drain pad", "#212529", 1.0, pin(X_P, 160.04), B(X_P, YP, 157.5))]
    # ---- Logic Board stubs ----
    C += [stub("st_gate_l_g", "TC4420 OUT (gate) at Logic Board terminal", "#fcc419", 0.5, pin(90.75, 122.02), B(90.75, YP, 119.5)),
          stub("st_gate_l_s", "TC4420 GND at Logic Board terminal", "#f1f3f5", 0.5, pin(90.75, 116.94), B(90.75, YP, 119.5)),
          stub("st_sense_l_a", "sense divider input (+)", "#15aabf", 0.4, pin(127.75, 122.02), B(127.75, YP, 119.5)),
          stub("st_sense_l_b", "sense divider input (-)", "#0b7285", 0.4, pin(127.75, 116.94), B(127.75, YP, 119.5)),
          stub("st_v12_p", "12 V+ into Logic Board terminal", "#ff922b", 0.8, pin(80.75, 122.02), B(80.75, YP, 119.48)),
          stub("st_v12_g", "GND into Logic Board terminal", "#212529", 0.8, pin(80.75, 116.94), B(80.75, YP, 119.48))]
    # ---- straight-across Gate+GND and Sense pairs (aligned U-slots at Z 137 / 127 on both facing walls) ----
    C.append(dict(n="gate_gnd", desc="Gate + GND twisted pair, Logic Board TC4420 to Power Board IRFP250N, straight across the lane", cols=["#fcc419", "#f1f3f5"], r=0.5, off=0.55, pitch=14.0, R=1.5,
        nodes=[B(90.75, YP, 119.5), B(92.5, YP, 137.0), B(172.0, YP, 137.0), B(X_P, YP, 144.5)]))
    C.append(dict(n="sense_pair", desc="Sense twisted pair, Power Board sense pad to Logic Board ADC divider, straight across the lane", cols=["#15aabf", "#0b7285"], r=0.4, off=0.4, pitch=12.0, R=1.5,
        nodes=[B(127.75, YP, 119.5), B(130.0, YP, 127.0), B(172.0, YP, 127.0), B(X_P, YP, 131.5)]))
    # ---- spark pair: out the bottom slot of the Power box, under the box, to the static split point ----
    C.append(dict(n="spark_trunk", desc="Twisted red + black spark leads, Power Board output to split point", cols=["#e03131", "#212529"], r=1.0, off=1.0, pitch=22.0, R=1.5,
        nodes=[B(X_P, YP, 157.5), B(X_P, SP_Y, 157.5), B(SP_X, SP_Y, 157.5), [SP_X + DX, SP_Y + DY, Z_SP, "s"], [276.0, SP_Y + DY, Z_SP, "s"], [276.0, SP_Y + DY, 112.0, "s"], [276.0, 300.0, 112.0, "s"]]))
    # ---- DROK -> resistor -> Power Board ----
    SPt = [X_P + DX, YPN, 56.0, "s"]
    C.append(dict(n="psu_pair", desc="Twisted pair (resistor lug lead + DROK - lead) from the Power Board PSU pad down to the split point over the DROK", cols=["#f06595", "#212529"], r=1.0, off=1.0, pitch=24.0, R=1.5,
        nodes=[B(X_P, YP, 118.5), SPt]))
    C.append(dict(n="lead_hv", desc="Resistor lug (rear) to Power Board HV-in pad, joins the PSU pair at the split point", cols=["#f06595"], r=1.0, off=0.0, pitch=0.0, R=3.0,
        nodes=[SPt, [RESA[0], RESA[1], 56.0, "s"], [RESA[0], RESA[1], Z_LUG, "s"]]))
    C.append(dict(n="lead_drok_neg", desc="DROK - (black): from the split point over the DROK to its - terminal", cols=["#212529"], r=1.0, off=0.0, pitch=0.0, R=3.0,
        nodes=[SPt, [X_P + DX, 490.0, 56.0, "s"], [250.0, 490.0, 56.0, "s"], [250.0, 490.0, 24.0, "s"], [250.0, 481.6, 24.0, "s"]]))
    C.append(dict(n="drok_pos", desc="DROK + (red) to the 50 W resistor front lug (the resistor is inline with the + rail)", cols=["#e03131"], r=1.0, off=0.0, pitch=0.0, R=3.0,
        nodes=[[RESB[0], RESB[1], Z_LUG, "s"], [RESB[0], 315.0, Z_LUG, "s"], [RESB[0], 315.0, 48.0, "s"], [49.5, 315.0, 48.0, "s"], [49.5, 484.0, 50.0, "s"], [232.0, 484.0, 50.0, "s"], [232.0, 484.0, 24.0, "s"], [232.0, 481.6, 24.0, "s"]]))
    # ---- 12 V side: Logic (slot X 80, top wall) and all loads fan out of two stacked Wago 221-415 nuts (+12 V low, GND high) ----
    OR, BK = "#ff922b", "#212529"
    C.append(dict(n="v12_logic", desc="12 V+ (orange) and GND (black) twisted pair, Wago split point to Logic Board (TC4420 supply)", cols=[OR, BK], r=0.8, off=0.8, pitch=18.0, R=3.0,
        nodes=[B(80.75, YP, 119.48), B(80.0, YP, 150.0), [80.0 + DX, YPN, 185.0, "s"], [-85.0, YPN, 185.0, "s"], [-85.0, 430.0, 185.0, "s"], [-85.0, 430.0, WZS, "s"], [-85.0, WYS, WZS, "s"]]))
    C.append(dict(n="v12_supply", desc="12 V 2 A supply twisted pair to the Wago split point", cols=[OR, BK], r=1.0, off=1.0, pitch=18.0, R=1.5,
        nodes=[[-45.4, 455.0, 14.0, "s"], [-49.0, 455.0, 14.0, "s"], [-49.0, WYS, WZS, "s"], [-73.0, WYS, WZS, "s"]]))
    C.append(dict(n="v12_shield", desc="12 V+ / GND to CNC Shield V3 blue 12-36 V terminal (through the Uno enclosure -X wall slot)", cols=[OR, BK], r=0.9, off=0.9, pitch=18.0, R=3.0,
        nodes=[[-64.5, 396.0, 12.0, "s"], [-56.0, 394.2, 25.7, "s"], [-36.2, 394.2, 25.7, "s"]]))
    C.append(dict(n="v12_pump", desc="12 V+ / GND to the 12 V diaphragm pump", cols=[OR, BK], r=0.8, off=0.8, pitch=18.0, R=3.0,
        nodes=[[-97.0, WYS, WZS, "s"], [-97.0, 270.0, WZS, "s"], [-100.0, 270.0, 22.0, "s"], [-100.0, 256.4, 22.0, "s"]]))
    C.append(dict(n="v12_worm", desc="12 V+ / GND to the worm gear take-up motor (slack bow, rides with the wire C-frame)", cols=[OR, BK], r=0.8, off=0.8, pitch=18.0, R=3.0,
        nodes=[[-91.0, WYS, WZS, "s"], [-91.0, 290.0, WZS, "s"], [-91.0, 290.0, 150.0, "s"], [10.0, 236.0, 150.0, "s"], [118.0, 171.0, 150.0, "x", 230.0, 0.0, -1.0, 0.0]]))
    for nm, px, rr in (("pump", -97.0, 0.8), ("worm", -91.0, 0.8), ("logic", -85.0, 0.8), ("shield", -79.0, 0.9), ("supply", -73.0, 1.0)):
        C.append(dict(n="w_%s_p" % nm, desc="%s + lead (orange) into the +12 V Wago nut" % nm, cols=[OR], r=rr, off=0.0, pitch=0.0, R=1.5,
            nodes=[[px, WYS, WZS, "s"], [px, WYS + 4.0, WZP, "s"], [px, 457.0, WZP, "s"]]))
        C.append(dict(n="w_%s_g" % nm, desc="%s GND lead (black) into the GND Wago nut" % nm, cols=[BK], r=rr, off=0.0, pitch=0.0, R=1.5,
            nodes=[[px, WYS, WZS, "s"], [px, WYS + 4.0, WZG, "s"], [px, 457.0, WZG, "s"]]))
    # ---- stepper motor cables (4 core), out through the front-wall slots of the Uno enclosure ----
    GX = ["#40c057", "#2b8a3e", "#8ce99a", "#69db7c"]; GY = ["#4dabf7", "#1971c2", "#a5d8ff", "#74c0fc"]
    C.append(dict(n="mot_x", desc="X stepper (shorter NEMA17) 4-core cable from the CNC Shield X header", cols=GX, r=0.5, off=0.7, pitch=40.0, R=4.0,
        nodes=[[-6.4, 372.5, 29.2, "s"], [-6.4, 372.5, 33.5, "s"], [-6.4, 346.0, 33.5, "s"], [-53.0, 346.0, 33.5, "s"], [-53.0, 346.0, 173.0, "s"], [-53.0, 330.0, 173.0, "s"], [-46.3, 330.0, 173.0, "s"]]))
    C.append(dict(n="mot_y", desc="Y stepper (taller NEMA17) 4-core cable from the CNC Shield Y header", cols=GY, r=0.5, off=0.7, pitch=40.0, R=4.0,
        nodes=[[9.6, 372.5, 29.2, "s"], [9.6, 372.5, 33.5, "s"], [9.6, 346.0, 33.5, "s"], [255.0, 346.0, 33.5, "s"], [255.0, 276.0, 33.5, "s"], [318.0, 276.0, 33.5, "s"], [318.0, 406.0, 33.5, "s"], [290.0, 406.0, 45.0, "s"], [290.0, 400.3, 45.0, "s"]]))   # Rev 3.4: Y motor moved to rear-right
    return C

def cables():
    xc = XC
    return elec_cables() + [
      dict(n="spark_red", desc="Red (+) lead to workpiece clamp screw, Y slack bow", cols=["#e03131"], r=1.0, off=0.0, pitch=0.0, R=10.0,
           nodes=[[S_ANCH[0], S_ANCH[1], S_ANCH[2], "s"], [S_ANCH[0], S_ANCH[1] - 4.0, Z_BOW, "s"], [CL_XC[1], YT_NOM + 7.0, Z_BOW, "y", 262.0, 1.0, 0.0, 0.0], [CL_XC[1], YT_NOM + 7.0, 71.0, "y"]]),
      dict(n="spark_black", desc="Black (-) lead to upper MK8 nozzle, X slack bow", cols=["#212529"], r=1.0, off=0.0, pitch=0.0, R=10.0,
           nodes=[[S_ANCH[0], S_ANCH[1], S_ANCH[2], "s"], [S_ANCH[0], S_ANCH[1] - 4.0, Z_BOW, "s"], [xc + 37.0, YW, NZ_TOP, "x", 225.0, 1.0, -0.7, 0.0], [xc + 12.0, YW, NZ_TOP, "x"]]),
    ]

def env_r(c): return c["off"] + c["r"]

def _norm(v):
    l = math.sqrt(sum(a * a for a in v)) or 1.0
    return [a / l for a in v]

def bow_h(d, L):
    """bow height h so that the sampled parabola (BOWN segments) has arc length L over chord d (bisection; mirrored in the Page)"""
    if L <= d: return 0.0
    def arc(h):
        tot = 0.0
        for k in range(BOWN):
            t0 = k / BOWN; t1 = (k + 1) / BOWN
            ds = 4.0 * h * (t1 * (1 - t1) - t0 * (1 - t0))
            tot += math.sqrt((d / BOWN) ** 2 + ds * ds)
        return tot
    lo, hi = 0.0, L
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        if arc(mid) < L: lo = mid
        else: hi = mid
    return 0.5 * (lo + hi)

def resolve(c, xw, yt):
    dx, dy = xw - XC, yt - YT_NOM
    P = []
    for nd in c["nodes"]:
        o = [dx if nd[3] == "x" else 0.0, dy if nd[3] == "y" else 0.0, 0.0]
        P.append([nd[0] + o[0], nd[1] + o[1], nd[2] + o[2]])
    return P

def centerline(c, xw, yt):
    """returns (points, info) where info lists the bow segments (chord d, slack L, bow height h, taut flag)"""
    P = resolve(c, xw, yt); pts = [P[0]]; info = []
    for i in range(1, len(P)):
        nd = c["nodes"][i]; L = nd[4] if len(nd) > 4 else 0.0
        a, b = P[i - 1], P[i]
        if L > 0:
            ch = [b[k] - a[k] for k in range(3)]; d = math.sqrt(sum(q * q for q in ch))
            hint = [nd[5], nd[6], nd[7]]; u = _norm(ch)
            dp = sum(hint[k] * u[k] for k in range(3)); perp = [hint[k] - dp * u[k] for k in range(3)]; perp = _norm(perp)
            h = bow_h(d, L)
            info.append(dict(seg=i, d=d, L=L, h=h, taut=bool(d >= L)))
            for k in range(1, BOWN + 1):
                t = k / BOWN; s = 4.0 * t * (1.0 - t) * h
                pts.append([a[q] + ch[q] * t + perp[q] * s for q in range(3)])
        else:
            pts.append(b)
    # rounded corners (quadratic bezier), radius limited to half of the adjacent segments
    R = c["R"]; out = [pts[0]]
    for i in range(1, len(pts) - 1):
        V, A, B = pts[i], pts[i - 1], pts[i + 1]
        la = math.dist(V, A); lb = math.dist(V, B); r = min(R, 0.5 * la, 0.5 * lb)
        ua = [(A[k] - V[k]) / la for k in range(3)]; ub = [(B[k] - V[k]) / lb for k in range(3)]
        cosang = sum(ua[k] * ub[k] for k in range(3))
        if r < 0.2 or cosang < -0.9995:
            out.append(V); continue
        p0 = [V[k] + ua[k] * r for k in range(3)]; p1 = [V[k] + ub[k] * r for k in range(3)]
        for j in range(0, 7):
            t = j / 6.0
            out.append([(1 - t) ** 2 * p0[k] + 2 * (1 - t) * t * V[k] + t * t * p1[k] for k in range(3)])
    out.append(pts[-1])
    return out, info

def length(pts): return sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))

def sweep(pts, r, sides=12):
    """closed capped tube mesh (vertices, faces) around the polyline using parallel-transport frames"""
    pts = np.asarray(pts, float)
    keep = [0]
    for i in range(1, len(pts)):
        if np.linalg.norm(pts[i] - pts[keep[-1]]) > 0.4: keep.append(i)
    pts = pts[keep]
    n = len(pts); T = np.zeros((n, 3))
    for i in range(n):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, n - 1)]; t = b - a; T[i] = t / np.linalg.norm(t)
    ref = np.array([0.0, 0.0, 1.0]) if abs(T[0][2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    e1 = np.cross(T[0], ref); e1 /= np.linalg.norm(e1)
    V = []; 
    for i in range(n):
        if i > 0:
            e1 = e1 - T[i] * np.dot(e1, T[i]); e1 /= np.linalg.norm(e1)
        e2 = np.cross(T[i], e1)
        for k in range(sides):
            th = 2 * math.pi * k / sides
            V.append(pts[i] + r * (math.cos(th) * e1 + math.sin(th) * e2))
    F = []
    for i in range(n - 1):
        for k in range(sides):
            a = i * sides + k; b = i * sides + (k + 1) % sides; c2 = (i + 1) * sides + k; d = (i + 1) * sides + (k + 1) % sides
            F += [[a, c2, b], [b, c2, d]]
    V.append(pts[0]); V.append(pts[-1]); c0 = len(V) - 2; c1 = len(V) - 1
    for k in range(sides):
        F.append([c0, k, (k + 1) % sides]); F.append([c1, (n - 1) * sides + (k + 1) % sides, (n - 1) * sides + k])
    F = np.array(F)[:, ::-1]
    return np.array(V), F

def export_meta():
    out = []
    for c in cables():
        nodes = []
        for nd in c["nodes"]:
            n = list(nd) + [0.0] * (8 - len(nd)) if len(nd) < 8 else list(nd)
            nodes.append([round(float(n[0]), 2), round(float(n[1]), 2), round(float(n[2]), 2), n[3], float(n[4]), float(n[5]), float(n[6]), float(n[7])])
        out.append(dict(n=c["n"], cols=c["cols"], r=c["r"], off=c["off"], pitch=c["pitch"], R=c["R"], nodes=nodes))
    return out

if __name__ == "__main__":
    poses = [(XC, YT_NOM)] + [(x, y) for x in (XW_MIN, XW_MAX) for y in (YT_MIN, YT_MAX)]
    for c in cables():
        Ls = []; inf = []
        for xw, yt in poses:
            p, i = centerline(c, xw, yt); Ls.append(length(p)); inf += i
        print(c["n"], "len mm min %.0f max %.0f" % (min(Ls), max(Ls)), [("d%.0f L%.0f h%.0f%s" % (q["d"], q["L"], q["h"], " TAUT" if q["taut"] else "")) for q in inf][:5])
