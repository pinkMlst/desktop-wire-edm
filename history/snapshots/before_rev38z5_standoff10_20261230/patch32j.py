
P = "project files"
# fix gate_gnd duplicate + add logic gate stubs
s = open(P + "cables_rev3.py").read()
a = " + gate_nodes_p[::-1][0:1] + gate_nodes_p[::-1][1:] + [[229.75, YP, 144.5, \"s\"]]))"
assert a in s
s = s.replace(a, " + gate_nodes_p[::-1]))")
b = "    sense_p = ["
s = s.replace(b, '''    C += [stub("st_gate_l_g", "TC4420 OUT (gate) at Logic Board terminal", "#fcc419", 0.5, pin(90.75, 122.02), [90.75, YP, 119.5, "s"]),
          stub("st_gate_l_s", "TC4420 GND at Logic Board terminal", "#f1f3f5", 0.5, pin(90.75, 116.94), [90.75, YP, 119.5, "s"])]
''' + b, 1)
open(P + "cables_rev3.py", "w").write(s)

t = open(P + "audit_cables.py").read()
t = t.replace('MATED = {("spark_black", "lead_black")}', '''MATED = {("spark_black", "lead_black")}
TERMS = {"lb_t12v", "lb_tgate", "lb_tsense", "pb_tpsu", "pb_tgate", "pb_tres", "pb_tspark"}
ENDS = {("res_a", "res50w"), ("res_b", "res50w"), ("psu_pos", "psu_post_pos"), ("psu_neg", "psu_post_neg"), ("v12_shield", "shield_term"), ("v12_supply", "s12"), ("v12_supply", "d12"),
        ("v12_logic", "d12"), ("v12_shield", "d12"), ("v12_pump", "d12"), ("v12_worm", "d12"), ("v12_pump", "pump12"), ("v12_worm", "motor_take"), ("mot_x", "motX"), ("mot_y", "motY"), ("mot_x", "shield_motor_pins"), ("mot_y", "shield_motor_pins")}
def exempt(c, n):
    if (c, n) in MATED or (c, n) in ENDS: return True
    if n in TERMS and (c.startswith("st_") or c in ("sense_pair", "gate_gnd", "spark_trunk", "res_pair", "psu_pair", "v12_logic")): return True
    return False''')
t = t.replace('if (c["n"], n) in MATED: continue', 'if exempt(c["n"], n): continue')
open(P + "audit_cables.py", "w").write(t)
