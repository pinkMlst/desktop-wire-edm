
P = "project files"
s = open(P + "cables_rev3.py").read()
s = s.replace("(e + 0.4) / math.cos(KT)", "(e + 0.6) / math.cos(KT)")
s = s.replace("380.2", "381.2")
open(P + "cables_rev3.py", "w").write(s)
t = open(P + "audit_cables.py").read()
def rep(a, b):
    global t
    assert a in t, a[:60]
    t = t.replace(a, b, 1)
rep("    bad = {}; gaps = {}", "    DYN = {c['n']: any(nd[3] in 'xy' for nd in c['nodes']) for c in cabs}; sbb0 = {}\n    bad = {}; gaps = {}")
rep("        sbb = {n: np.array([shifted[n].bounding_box()[:3], shifted[n].bounding_box()[3:]]) for n in names}", "        sbb = {n: np.array([shifted[n].bounding_box()[:3], shifted[n].bounding_box()[3:]]) for n in names}\n        if pi == 0: sbb0 = {n: sbb[n].copy() for n in names}")
rep("                if exempt(c[\"n\"], n): continue", "                if exempt(c[\"n\"], n): continue\n                if pi > 0 and not DYN[c['n']] and np.allclose(sbb[n], sbb0[n]): continue")
rep("                if frozenset((a, b)) in SAME_BUNDLE or junction(a, b, EN): continue", "                if frozenset((a, b)) in SAME_BUNDLE or junction(a, b, EN): continue\n                if pi > 0 and not DYN[a] and not DYN[b]: continue")
open(P + "audit_cables.py", "w").write(t)
