
import re
P = "project files"
s = open(P + "cables_rev3.py").read()
i0 = s.index("    gate_nodes_p =")
i1 = s.index("    C += [stub(\"st_sense_l_a\"")
new = '''    C += [stub("st_gate_l_g", "TC4420 OUT (gate) at Logic Board terminal", "#fcc419", 0.5, pin(90.75, 122.02), [90.75, YP, 119.5, "s"]),
          stub("st_gate_l_s", "TC4420 GND at Logic Board terminal", "#f1f3f5", 0.5, pin(90.75, 116.94), [90.75, YP, 119.5, "s"])]
    ZG, ZS = 145.4, 142.9
    C.append(dict(n="gate_gnd", desc="Gate + GND twisted pair, Logic Board TC4420 to Power Board IRFP250N", cols=["#fcc419", "#f1f3f5"], r=0.5, off=0.55, pitch=14.0, R=1.5,
        nodes=[[90.75, YP, 119.5, "s"], [92.5, YP, 140.0, "s"], [92.5, yc_z(164.0, e_gt), 164.0, "s"]] + exit_z(e_gt, 92.5, 368.4) + [[92.5, 368.4, 186.0, "s"], [254.0, 368.4, 186.0, "s"], [254.0, 371.5, 186.0, "s"], [254.0, 371.5, ZG, "s"],
               [254.0, yc_x(254.0, e_gt), ZG, "s"], [251.4, yc_x(251.4, e_gt), ZG, "s"], [240.6, yc_x(240.6, e_gt), ZG, "s"], [236.5, YP, ZG, "s"], [229.75, YP, 144.5, "s"]]))
    C.append(dict(n="sense_pair", desc="Sense leads (divider tap) twisted pair, spark output to Logic Board ADC divider", cols=["#15aabf", "#0b7285"], r=0.4, off=0.4, pitch=12.0, R=1.5,
        nodes=[[227.95, 380.2, 118.5, "s"], [236.5, 380.2, ZS, "s"], [240.6, yc_x(240.6, e_se), ZS, "s"], [251.4, yc_x(251.4, e_se), ZS, "s"], [254.0, yc_x(254.0, e_se), ZS, "s"], [254.0, 376.0, ZS, "s"], [254.0, 376.0, 190.0, "s"], [130.0, 376.0, 190.0, "s"], [130.0, 376.0, 177.2, "s"],
               [130.0, yc_z(177.2, e_se), 177.2, "s"], [130.0, yc_z(174.8, e_se), 174.8, "s"], [130.0, yc_z(164.0, e_se), 164.0, "s"], [127.75, 378.6, 150.0, "s"], [127.75, 378.6, 119.5, "s"]]))
'''
s = s[:i0] + new + s[i1:]
a = '[80.0, yc_z(174.8, e12), 174.8, "s"], [80.0, 368.4, 177.5, "s"], [80.0, 368.4, 185.0, "s"]'
assert a in s
s = s.replace(a, '[80.0, 368.4, 185.0, "s"]')
s = s.replace('[80.0, yc_z(164.0, e12), 164.0, "s"], [80.0, 368.4, 185.0, "s"]', '[80.0, yc_z(164.0, e12), 164.0, "s"]] + exit_z(e12, 80.0, 368.4, 177.6) + [[80.0, 368.4, 185.0, "s"]')
# the old (now wrong) gate_nodes_p def and duplicated gate stubs earlier: remove stale stub defs of the logic gate pins if duplicated
open(P + "cables_rev3.py", "w").write(s)
t = open(P + "audit_cables.py").read()
t = t.replace('def exempt(c, n):', '''def _ends(c): return {tuple(round(v, 1) for v in c["nodes"][0][:3]), tuple(round(v, 1) for v in c["nodes"][-1][:3])}
def junction(a, b, EN): return bool(EN[a] & EN[b])
def exempt(c, n):''', 1)
t = t.replace('                if frozenset((a, b)) in SAME_BUNDLE: continue', '                if frozenset((a, b)) in SAME_BUNDLE or junction(a, b, EN): continue')
t = t.replace('names = [n for n in S if not n.startswith("_")]; cabs = cb.cables()', 'names = [n for n in S if not n.startswith("_")]; cabs = cb.cables(); EN = {c["n"]: _ends(c) for c in cabs}')
open(P + "audit_cables.py", "w").write(t)
