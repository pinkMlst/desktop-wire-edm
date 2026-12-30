
P = "project files"
e = open(P + "export_viewer_scene.py").read()
def rep(s, a, b):
    assert a in s, a[:70]
    return s.replace(a, b, 1)
e = rep(e, 'GID = {"Frame": "frame", "Tank & Water": "tank", "Moving-X Wire C-Frame": "cframe", "Dual-Supported Y 3-Sided U-Table + Clamps": "utable", "Electronics Boxes": "elec", "Workpiece": "work"}',
 'GID = {"Frame": "frame", "Tank & Water": "tank", "Moving-X Wire C-Frame": "cframe", "Dual-Supported Y 3-Sided U-Table + Clamps": "utable", "Electronics Boxes": "elec", "Workpiece": "work", "Stationary Wire Supply": "supply", "Internal Electronics": "elec"}\nENCL = {"p11", "p12", "p13", "p14"}\nFRAME_X = {"gus_L", "gus_R"}')
e = rep(e, "    if n.startswith(\"_\"): continue\n    m = it.man", "    if n.startswith(\"_\") or n == \"wire_span\": continue\n    m = it.man")
e = rep(e, "    g = GID[it.ui]\n", "    g = GID[it.ui]\n    if n in ENCL: g = \"encl\"\n    if n in FRAME_X: g = \"frame\"\n")
e = rep(e, "q = np.clip(np.round((V + 100.0) / 0.01)", "q = np.clip(np.round((V + 130.0) / 0.01)")
e = rep(e, "cables=cb.export_meta())", "cables=cb.export_meta(), span=dict(a=[float(F1[0]), float(Y_RUN), float(Z_RUN)], dx=float(F2_DX), r=0.4, c=S['wire_span'].color), labels=[[t, round(p[0], 1), round(p[1], 1), round(p[2], 1), g, (h or ''), c] for (t, p, g, h, c) in S['_labels'] + __import__('elec_rev32').cable_labels()])")
open(P + "export_viewer_scene.py", "w").write(e)
# cable labels
s = open(P + "elec_rev32.py").read()
s += '''

def cable_labels():
    return [
     ("DROK + / - twisted pair to Power Board", (258.0, 430.0, 160.0), "cables", None, "#ff8787"),
     ("DROK + (red) and - (black) posts", (241.0, 492.0, 30.0), "cables", None, "#ff8787"),
     ("Gate + GND twisted pair, Logic to Power", (170.0, 368.4, 188.0), "cables", None, "#ffd43b"),
     ("Sense leads, spark gap / Power output to Logic ADC divider", (190.0, 376.0, 193.0), "cables", None, "#66d9e8"),
     ("Spark + (red) to workpiece clamp, - (black) to upper wire guide", (276.0, 340.0, 112.0), "cables", None, "#ff8787"),
     ("Resistor leads (Power Board to 10 ohm)", (254.0, 373.0, 108.0), "cables", None, "#faa2c1"),
     ("12 V to Logic Board (TC4420 supply)", (-20.0, 368.4, 185.0), "cables", None, "#ffa94d"),
     ("12 V to CNC Shield V3 blue terminal", (-56.0, 420.0, 4.0), "cables", None, "#ffa94d"),
     ("12 V to pump", (-80.0, 340.0, 4.0), "cables", None, "#ffa94d"),
     ("12 V to worm gear motor (bow rides the C-frame)", (-72.0, 300.0, 70.0), "cables", None, "#ffa94d"),
     ("X stepper cable (green, from Shield X header)", (-53.0, 363.5, 110.0), "cables", None, "#8ce99a"),
     ("Y stepper cable (blue, from Shield Y header)", (-57.0, 150.0, 36.0), "cables", None, "#74c0fc"),
    ]
'''
open(P + "elec_rev32.py", "w").write(s)
# scene: shield terminal blue
t = open(P + "scene_rev3.py").read()
a = 'add("shield_term", U(1.0, 11.0, 22.0, 36.0, sz1, sz1 + 10.0), "elec", "#2f9e44", "", "shield 12-36 V motor power terminal", EL)'
assert a in t
t = t.replace(a, a.replace("#2f9e44", "#74c0fc").replace("shield 12-36 V motor power terminal", "shield 12-36 V blue motor power terminal"))
open(P + "scene_rev3.py", "w").write(t)
