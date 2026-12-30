
P = "project files"
s = open(P).read()
i0 = s.index('CC = {"gate_gnd"'); i1 = s.index("def cab_line")
s = s[:i0] + 'CC = {c["n"]: ("#343a40" if c["cols"][0] in ("#212529",) else c["cols"][0]) for c in cb.cables()}\n' + s[i1:]
s = s.replace('        if only and c["n"] not in only: continue', '        if only and c["n"] not in only: continue\n        if c["n"].startswith("st_"): continue')
a = s.index("axp.legend(handles=["); b = s.index('loc="lower right", fontsize=7.5, framealpha=0.92)')
new = 'axp.legend(handles=[Line2D([0], [0], color=CC[k], lw=2, label=l) for k, l in (("psu_pair", "DROK + / - pair to Power Board"), ("gate_gnd", "Gate + GND pair, Logic to Power"), ("sense_pair", "Sense pair, spark tap to Logic"), ("spark_trunk", "spark pair, then red / black bows"), ("res_pair", "10 ohm resistor pair"), ("v12_logic", "12 V runs (Logic, shield, pump, worm)"), ("mot_x", "X stepper cable"), ("mot_y", "Y stepper cable"))] + [Line2D([0], [0], color="#888", lw=1, ls="--", label="bow at X / Y travel extremes")], '
s = s[:a] + new + s[b:]
open(P, "w").write(s)
