
P = "project files"
s = open(P + "cables_rev3.py").read()
i0 = s.index("def cables():")
i1 = s.index("def env_r(c)")
new = '''
# ---------------- Rev 3.2 internal wiring ----------------
KT = 48.0 * math.pi / 180.0
def yc_x(X, e):
    """Power box +X comb slot (wedge, 48 deg): wire centreline Y at X (in 240.6..251.4), clear of the tooth underside by 0.4 mm"""
    return 378.0 - math.tan(KT) * (X - 240.6) - (e + 0.4) / math.cos(KT)
def yc_z(Z, e):
    """Logic box +Z comb slot: wire centreline Y at Z (in 164..174.8)"""
    return 378.0 - math.tan(KT) * (Z - 164.0) - (e + 0.4) / math.cos(KT)
YP = 377.6          # wire plane above the terminals (terminal screws top out at Y 375.4)
PIN_X_P, PIN_X_L = 229.75, None
def pin(x, z): return [x, 375.4, z, "s"]
def stub(n, desc, col, r, a, b):
    return dict(n=n, desc=desc, cols=[col], r=r, off=0.0, pitch=0.0, R=1.0, nodes=[a, b])

def elec_cables():
    C = []
    # ---- Power box side (slot Z centres 119.25 / 131.75 / 144.25 / 156.75) ----
    e_sp, e_rs, e_gt, e_se, e_ps = 2.0, 1.8, 1.05, 0.8, 2.0
    # spark pair (red + to workpiece clamp, black - to upper brass wire guide)
    C += [stub("st_spark_red", "spark + (red) from Power Board spark terminal", "#e03131", 1.0, pin(229.75, 121.04), [229.75, YP, 118.5, "s"]),
          stub("st_spark_blk", "spark - (black) from IRFP250N drain", "#212529", 1.0, pin(229.75, 115.96), [229.75, YP, 118.5, "s"])]
    C.append(dict(n="spark_trunk", desc="Twisted red + black spark leads, Power Board output to split point", cols=["#e03131", "#212529"], r=1.0, off=1.0, pitch=22.0, R=1.5,
        nodes=[[229.75, YP, 118.5, "s"], [236.5, YP, 119.25, "s"], [240.6, yc_x(240.6, e_sp), 119.25, "s"], [251.4, yc_x(251.4, e_sp), 119.25, "s"], [254.5, 368.4, 119.25, "s"], [276.0, 368.4, 112.0, "s"], [S_ANCH[0], S_ANCH[1], S_ANCH[2], "s"]]))
    # resistor pair (+ rail to 50 W 10 ohm resistor and back)
    C += [stub("st_res_a", "10 ohm resistor lead A to Power Board", "#f06595", 0.9, pin(229.75, 128.96), [229.75, YP, 131.5, "s"]),
          stub("st_res_b", "10 ohm resistor lead B to Power Board", "#c2255c", 0.9, pin(229.75, 134.04), [229.75, YP, 131.5, "s"])]
    C.append(dict(n="res_pair", desc="Twisted pair, Power Board to the external 50 W 10 ohm resistor", cols=["#f06595", "#c2255c"], r=0.9, off=0.9, pitch=20.0, R=1.5,
        nodes=[[229.75, YP, 131.5, "s"], [236.5, YP, 131.75, "s"], [240.6, yc_x(240.6, e_rs), 131.75, "s"], [251.4, yc_x(251.4, e_rs), 131.75, "s"], [254.0, 373.0, 131.75, "s"], [254.0, 373.0, 94.0, "s"]]))
    C += [dict(n="res_a", desc="Resistor lead A", cols=["#f06595"], r=0.9, off=0.0, pitch=0.0, R=1.5, nodes=[[254.0, 373.0, 94.0, "s"], [254.0, 363.5, 88.0, "s"], [250.4, 363.5, 88.0, "s"]]),
          dict(n="res_b", desc="Resistor lead B", cols=["#c2255c"], r=0.9, off=0.0, pitch=0.0, R=1.5, nodes=[[254.0, 373.0, 94.0, "s"], [254.0, 373.0, 56.0, "s"], [254.0, 366.3, 56.0, "s"], [250.4, 366.3, 56.0, "s"]])]
    # gate + sense into slot 3
    C += [stub("st_gate_g", "gate drive to IRFP250N gate", "#fcc419", 0.5, pin(229.75, 147.04), [229.75, YP, 144.5, "s"]),
          stub("st_gate_s", "gate return to IRFP250N source/GND", "#f1f3f5", 0.5, pin(229.75, 141.96), [229.75, YP, 144.5, "s"]),
          stub("st_sense_a", "sense lead (+) tap on spark terminal", "#15aabf", 0.4, [227.95, 375.4, 121.04, "s"], [227.95, 380.2, 118.5, "s"]),
          stub("st_sense_b", "sense lead (-) tap on spark terminal", "#0b7285", 0.4, [227.95, 375.4, 115.96, "s"], [227.95, 380.2, 118.5, "s"])]
    gate_nodes_p = [[229.75, YP, 144.5, "s"], [236.5, YP, 143.5, "s"], [240.6, yc_x(240.6, e_gt), 143.5, "s"], [251.4, yc_x(251.4, e_gt), 143.5, "s"], [253.2, 371.5, 143.5, "s"]]
    C.append(dict(n="gate_gnd", desc="Gate + GND twisted pair, Logic Board TC4420 to Power Board IRFP250N", cols=["#fcc419", "#f1f3f5"], r=0.5, off=0.55, pitch=14.0, R=1.5,
        nodes=[[90.75, YP, 119.5, "s"], [92.5, YP, 140.0, "s"], [92.5, yc_z(164.0, e_gt), 164.0, "s"], [92.5, yc_z(174.8, e_gt), 174.8, "s"], [92.5, 368.4, 177.5, "s"], [92.5, 368.4, 186.0, "s"], [253.2, 368.4, 186.0, "s"], [253.2, 371.5, 180.0, "s"]] + gate_nodes_p[::-1][0:1] + gate_nodes_p[::-1][1:] + [[229.75, YP, 144.5, "s"]]))
    sense_p = [[236.5, 380.2, 145.55, "s"], [240.6, yc_x(240.6, e_se), 145.55, "s"], [251.4, yc_x(251.4, e_se), 145.55, "s"], [255.2, 373.8, 145.55, "s"]]
    C.append(dict(n="sense_pair", desc="Sense leads (divider tap) twisted pair, Spark output to Logic Board ADC divider", cols=["#15aabf", "#0b7285"], r=0.4, off=0.4, pitch=12.0, R=1.5,
        nodes=[[227.95, 380.2, 118.5, "s"], [236.5, 380.2, 145.55, "s"], [240.6, yc_x(240.6, e_se), 145.55, "s"], [251.4, yc_x(251.4, e_se), 145.55, "s"], [255.2, 373.8, 145.55, "s"], [255.2, 373.8, 190.0, "s"], [130.0, 373.8, 190.0, "s"], [130.0, 373.8, 177.5, "s"], [130.0, yc_z(174.8, e_se), 174.8, "s"], [130.0, yc_z(164.0, e_se), 164.0, "s"], [127.75, 378.6, 150.0, "s"], [127.75, 378.6, 119.5, "s"]]))
    C += [stub("st_sense_l_a", "sense divider input (+)", "#15aabf", 0.4, [127.75, 375.4, 122.02, "s"], [127.75, 378.6, 119.5, "s"]),
          stub("st_sense_l_b", "sense divider input (-)", "#0b7285", 0.4, [127.75, 375.4, 116.94, "s"], [127.75, 378.6, 119.5, "s"])]
    # PSU pair
    C += [stub("st_psu_pos", "DROK + into Power Board PSU terminal", "#e03131", 1.0, pin(229.75, 160.04), [229.75, YP, 157.5, "s"]),
          stub("st_psu_neg", "DROK - into Power Board PSU terminal", "#212529", 1.0, pin(229.75, 154.96), [229.75, YP, 157.5, "s"])]
    C.append(dict(n="psu_pair", desc="DROK 0-60 V + (red) and - (black) twisted pair to Power Board", cols=["#e03131", "#212529"], r=1.0, off=1.0, pitch=24.0, R=1.5,
        nodes=[[229.75, YP, 157.5, "s"], [236.5, YP, 156.75, "s"], [240.6, yc_x(240.6, e_ps), 156.75, "s"], [251.4, yc_x(251.4, e_ps), 156.75, "s"], [254.5, 368.4, 156.75, "s"], [258.0, 368.4, 156.75, "s"], [258.0, 490.0, 156.75, "s"], [258.0, 490.0, 24.0, "s"], [241.0, 490.0, 24.0, "s"]]))
    C += [dict(n="psu_pos", desc="DROK + terminal (red)", cols=["#e03131"], r=1.0, off=0.0, pitch=0.0, R=2.0, nodes=[[241.0, 490.0, 24.0, "s"], [232.0, 490.0, 24.0, "s"], [232.0, 481.6, 24.0, "s"]]),
          dict(n="psu_neg", desc="DROK - terminal (black)", cols=["#212529"], r=1.0, off=0.0, pitch=0.0, R=2.0, nodes=[[241.0, 490.0, 24.0, "s"], [250.0, 490.0, 24.0, "s"], [250.0, 481.6, 24.0, "s"]])]
    # ---- Logic box side: 12 V in (slot X 80) ----
    e12 = 1.6
    C += [stub("st_v12_p", "12 V+ into Logic Board terminal", "#ff922b", 0.8, pin(80.75, 122.02), [80.75, YP, 119.48, "s"]),
          stub("st_v12_g", "GND into Logic Board terminal", "#212529", 0.8, pin(80.75, 116.94), [80.75, YP, 119.48, "s"])]
    C.append(dict(n="v12_logic", desc="12 V+ (orange) and GND (black) from distribution block to Logic Board (TC4420 supply)", cols=["#ff922b", "#212529"], r=0.8, off=0.8, pitch=18.0, R=3.0,
        nodes=[[80.75, YP, 119.48, "s"], [80.0, YP, 150.0, "s"], [80.0, yc_z(164.0, e12), 164.0, "s"], [80.0, yc_z(174.8, e12), 174.8, "s"], [80.0, 368.4, 177.5, "s"], [80.0, 368.4, 185.0, "s"], [-64.0, 368.4, 185.0, "s"], [-64.0, 430.0, 185.0, "s"], [-64.0, 430.0, 4.0, "s"], [-64.0, 445.6, 4.0, "s"]]))
    # ---- 12 V supply chain ----
    C.append(dict(n="v12_supply", desc="12 V 2 A supply to distribution block", cols=["#ff922b", "#212529"], r=1.0, off=1.0, pitch=18.0, R=1.5,
        nodes=[[-45.4, 455.0, 14.0, "s"], [-47.8, 455.0, 14.0, "s"], [-47.8, 455.0, 4.0, "s"], [-50.2, 455.0, 4.0, "s"]]))
    C.append(dict(n="v12_shield", desc="12 V+ / GND to CNC Shield V3 blue 12-36 V terminal", cols=["#ff922b", "#212529"], r=0.9, off=0.9, pitch=18.0, R=3.0,
        nodes=[[-56.0, 445.6, 4.0, "s"], [-56.0, 430.0, 4.0, "s"], [-56.0, 394.2, 25.7, "s"], [-36.2, 394.2, 25.7, "s"]]))
    C.append(dict(n="v12_pump", desc="12 V+ / GND to the 12 V diaphragm pump", cols=["#ff922b", "#212529"], r=0.8, off=0.8, pitch=18.0, R=3.0,
        nodes=[[-80.0, 445.6, 4.0, "s"], [-80.0, 270.0, 4.0, "s"], [-100.0, 270.0, 22.0, "s"], [-100.0, 256.4, 22.0, "s"]]))
    C.append(dict(n="v12_worm", desc="12 V+ / GND to the worm gear take-up motor (slack bow, rides with the wire C-frame)", cols=["#ff922b", "#212529"], r=0.8, off=0.8, pitch=18.0, R=3.0,
        nodes=[[-72.0, 445.6, 4.0, "s"], [-72.0, 290.0, 4.0, "s"], [-72.0, 290.0, 150.0, "s"], [10.0, 268.0, 150.0, "s"], [116.0, 249.0, 150.0, "x", 230.0, 0.0, -1.0, 0.0]]))
    # ---- stepper motor cables (4 core) ----
    GX = ["#40c057", "#2b8a3e", "#8ce99a", "#69db7c"]; GY = ["#4dabf7", "#1971c2", "#a5d8ff", "#74c0fc"]
    C.append(dict(n="mot_x", desc="X stepper (shorter NEMA17) 4-core cable from the CNC Shield X header", cols=GX, r=0.5, off=0.7, pitch=40.0, R=4.0,
        nodes=[[-6.5, 372.5, 29.2, "s"], [-6.5, 372.5, 33.5, "s"], [-6.5, 363.5, 33.5, "s"], [-53.0, 363.5, 33.5, "s"], [-53.0, 363.5, 173.0, "s"], [-53.0, 330.0, 173.0, "s"], [-46.3, 330.0, 173.0, "s"]]))
    C.append(dict(n="mot_y", desc="Y stepper (taller NEMA17) 4-core cable from the CNC Shield Y header", cols=GY, r=0.5, off=0.7, pitch=40.0, R=4.0,
        nodes=[[9.6, 372.5, 29.2, "s"], [9.6, 372.5, 36.0, "s"], [9.6, 358.0, 36.0, "s"], [-57.0, 358.0, 36.0, "s"], [-57.0, -66.0, 36.0, "s"], [10.0, -66.0, 36.0, "s"], [10.0, -66.0, 45.0, "s"], [10.0, -60.3, 45.0, "s"]]))
    return C

def cables():
    xc = XC
    return elec_cables() + [
      dict(n="spark_red", desc="Red (+) lead to workpiece clamp screw, Y slack bow", cols=["#e03131"], r=1.0, off=0.0, pitch=0.0, R=10.0,
           nodes=[[S_ANCH[0], S_ANCH[1], S_ANCH[2], "s"], [S_ANCH[0], S_ANCH[1] - 4.0, Z_BOW, "s"], [CL_XC[1], YT_NOM + 7.0, Z_BOW, "y", 262.0, 1.0, 0.0, 0.0], [CL_XC[1], YT_NOM + 7.0, 71.0, "y"]]),
      dict(n="spark_black", desc="Black (-) lead to upper MK8 nozzle, X slack bow", cols=["#212529"], r=1.0, off=0.0, pitch=0.0, R=10.0,
           nodes=[[S_ANCH[0], S_ANCH[1], S_ANCH[2], "s"], [S_ANCH[0], S_ANCH[1] - 4.0, Z_BOW, "s"], [xc + 37.0, YW, NZ_TOP, "x", 225.0, 1.0, -0.7, 0.0], [xc + 12.0, YW, NZ_TOP, "x"]]),
    ]

'''
s = s[:i0] + new.lstrip("\n") + s[i1:]
open(P + "cables_rev3.py", "w").write(s)
