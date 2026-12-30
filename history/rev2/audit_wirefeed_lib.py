import sys
sys.path.insert(0,"project files")
import numpy as np
def aabb_hit(a, b, eps=1e-4):
    return np.all(a[0] < b[1] - eps) and np.all(b[0] < a[1] - eps)
MATED = {frozenset(x) for x in [
    ("motY","shaftY"),("shaftY","coupY"),("coupY","screwY"),("screwY","brgY"),("brgY","p04_Y"),
    ("motX","shaftX"),("shaftX","coupX"),("coupX","screwX"),("screwX","brgX"),("brgX","p04_X"),
    ("railY","carY"),("railX","carX"),("tank","tank_rim"),("tank","tank_cradle"),
    ("brg_front","bolt_front"),("nut_front","bolt_front"),("bolthead_front","bolt_front"),
    ("nut_rear","bolt_rear"),("bolthead_rear","bolt_rear"),("p09b","bolt_rear"),
    ("bolt_spool","bolthead_spool"),("bolt_spool","nut_adjust"),("bolt_spool","nut_lock"),("spool_supply","bolt_spool"),
    ("nozzle_power","ring_terminal"),("nozzle_power","washer_m6"),("nozzle_power","nut_m6"),("ring_terminal","washer_m6"),("washer_m6","nut_m6"),
    ("shaft_take","spool_take"),("motor_take","shaft_take"),("p10","shaft_take"),
]}
def make_overlaps(S, skip_wire_blank=True, skip_wire_all=False):
    names = list(S); out = []
    def mated(a, b):
        if frozenset((a, b)) in MATED: return True
        ka, kb = S[a].kind, S[b].kind
        if "wire" in (ka, kb):
            o = b if ka == "wire" else a; w = a if ka == "wire" else b
            if skip_wire_all: return True
            if S[o].kind == "hw" or o == "p09b": return True
            if w == "lead_black" and o in ("ring_terminal","washer_m6","nut_m6"): return True
        return False
    for i in range(len(names)):
        for j in range(i+1, len(names)):
            a, b = names[i], names[j]
            if mated(a, b): continue
            if not aabb_hit(S[a].bounds, S[b].bounds): continue
            v = (S[a].man ^ S[b].man).volume()
            if v > 0.05:
                tag = "KERF" if {a,b} == {"wire_cut","blank"} else ""
                out.append((a, b, round(float(v), 3), tag))
    return out

