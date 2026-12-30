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

def cables():
    xc = XC
    return [
      dict(n="gate_gnd", desc="Gate + GND twisted pair, Logic Board to Power Board", cols=["#fcc419", "#f1f3f5"], r=0.5, off=0.55, pitch=14.0, R=4.0,
           nodes=[[LBOX_X1 + 0.2, GATE_Y, GATE_Z, "s"], [153.3, GATE_Y, GATE_Z, "s"], [153.3, GATE_Y, 52.0, "s"], [156.5, GATE_Y, 52.0, "s"], [156.5, GATE_Y, GATE_Z, "s"], [PBOX["x0"] - 0.2, GATE_Y, GATE_Z, "s"]]),
      dict(n="psu_pos", desc="DROK + (red) to Power Board", cols=["#e03131"], r=1.5, off=0.0, pitch=0.0, R=10.0,
           nodes=[[232.0, 481.0, 24.0, "s"], [232.0, 490.0, 24.0, "s"], [232.0, 490.0, 64.0, "s"], [232.0, 380.0, 64.0, "s"], [232.0, 380.0, PBOX["z0"] - 0.2, "s"]]),
      dict(n="psu_neg", desc="DROK - (black) to Power Board", cols=["#212529"], r=1.5, off=0.0, pitch=0.0, R=10.0,
           nodes=[[250.0, 481.0, 24.0, "s"], [250.0, 486.0, 24.0, "s"], [250.0, 486.0, 58.0, "s"], [250.0, 372.0, 58.0, "s"], [250.0, 372.0, PBOX["z0"] - 0.2, "s"]]),
      dict(n="spark_trunk", desc="Twisted red + black spark leads, Power Board to split point", cols=["#e03131", "#212529"], r=1.4, off=1.4, pitch=26.0, R=12.0,
           nodes=[[PBOX["x1"] + 0.2, 365.0, S_ANCH[2], "s"], [S_ANCH[0], 365.0, S_ANCH[2], "s"], [S_ANCH[0], S_ANCH[1], S_ANCH[2], "s"]]),
      dict(n="spark_red", desc="Red (+) lead to workpiece clamp screw, Y slack bow", cols=["#e03131"], r=1.4, off=0.0, pitch=0.0, R=10.0,
           nodes=[[S_ANCH[0], S_ANCH[1], S_ANCH[2], "s"], [S_ANCH[0], S_ANCH[1] - 4.0, Z_BOW, "s"], [CL_XC[1], YT_NOM + 7.0, Z_BOW, "y", 262.0, 1.0, 0.0, 0.0], [CL_XC[1], YT_NOM + 7.0, 71.0, "y"]]),
      dict(n="spark_black", desc="Black (-) lead to upper MK8 nozzle, X slack bow", cols=["#212529"], r=1.4, off=0.0, pitch=0.0, R=10.0,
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
