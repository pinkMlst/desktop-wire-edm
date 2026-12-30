
P = "project files"
s = open(P + "elec_rev32.py").read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) >= 1, a[:80]
    s = s.replace(a, b)
rep('    it["lb_tr_sense"] = (trace', '    it["lb_tr_sense"] = (trace')
# standoffs: top at 363.0
rep('s = cy(5.4, 352.4, YB0, hx, hz, 16); so = s if so is None else so + s\n    it["lb_standoffs"]', 's = cy(5.4, 352.4, 363.0, hx, hz, 16); so = s if so is None else so + s\n    it["lb_standoffs"]')
rep('t = cy(5.4, 352.4, YB0, hx, hz, 16); so = t if so is None else so + t', 't = cy(5.4, 352.4, 363.0, hx, hz, 16); so = t if so is None else so + t')
# shift helper
rep('def logic_items():', '''DY = 2.6   # printed standoffs top out at Y 363.0 (board bottom), the layout below was drawn from 360.4
def _lift(it):
    return {k: ((m if k.endswith("standoffs") else m.translate([0, DY, 0])), c, l) for k, (m, c, l) in it.items()}

def logic_items():''')
rep("    return it\n\ndef power_items():", "    return _lift(it)\n\ndef power_items():")
rep("    return it\n\nRES = dict", "    return _lift(it)\n\nRES = dict")
rep('    E = "encl"\n    L = [', '    E = "encl"\n    DYL = 2.6\n    L = [')
rep("    return L\n", "    return [(t, (p[0], p[1] + (DYL if (h == E and p[1] < 395) else 0.0), p[2]), g, h, c) for (t, p, g, h, c) in L]\n")
open(P + "elec_rev32.py", "w").write(s)
