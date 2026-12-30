"""Rev 3.2: internal electronics of the Logic and Power enclosures, external resistor, 12 V supply/distribution, pump, label anchors.
World frame: X right, Y rear, Z up. Boxes are vertical: the board plane is X-Z, board top surface at Y 362.0, components grow to +Y."""
import sys
sys.path.insert(0, "project files")
from r3_lib import *

YB0, YB1 = 360.4, 362.0          # perfboard Y (printed standoffs 8 mm above the box floor at Y 352.4)
def bxz(x0, x1, z0, z1, y0, y1): return box(x0, x1, y0, y1, z0, z1)
def cy(d, y0, y1, x, z, seg=24): return cyl_y(d, y0, y1, x, z, seg)
def cz(d, z0, z1, x, y, seg=24): return cyl_z(d, z0, z1, x, y, seg)
def cxx(d, x0, x1, y, z, seg=24): return cyl_x(d, x0, x1, y, z, seg)
def trace(pts, w=1.2, y0=362.0, h=0.8):
    m = None
    for (a, b) in zip(pts[:-1], pts[1:]):
        x0, x1 = sorted((a[0], b[0])); z0, z1 = sorted((a[1], b[1]))
        s = bxz(x0 - w/2, x1 + w/2, z0 - w/2, z1 + w/2, y0, y0 + h)
        m = s if m is None else m + s
    return m
def terminal(x0, z0, color, npos=2):
    zl = 5.08 * npos
    m = bxz(x0, x0 + 7.5, z0, z0 + zl, 362.0, 372.0)
    for i in range(npos):
        m = m + cy(4.4, 372.0, 372.8, x0 + 3.75, z0 + 2.54 + 5.08 * i, 16)
    return m
def axial(x, z0, z1, y, d=2.5):
    return cz(d, z0, z1, x, y, 16) + cy(0.7, 362.0, y, x, z0 + 0.3, 8) + cy(0.7, 362.0, y, x, z1 - 0.3, 8)

# ---- Logic board (box p13): board X 70..140, Z 113..163 ----
LB = dict(x0=70.0, x1=140.0, z0=113.0, z1=163.0)
LT = dict(t12=(77.0, 114.4), tgate=(87.0, 114.4), tsense=(124.0, 114.4))     # terminal (x0, z0), 7.5 x 10.16
# ---- Power board (box p11): board X 169.6..239.6, Z 113..163 ----
PB = dict(x0=169.6, x1=239.6, z0=113.0, z1=163.0)
PT = dict(tpsu=(226.0, 152.4), tgate=(226.0, 139.4), tres=(226.0, 126.4), tspark=(226.0, 113.4))

DY = 2.6   # printed standoffs top out at Y 363.0 (board bottom), the layout below was drawn from 360.4
def _lift(it):
    return {k: ((m if k.endswith("standoffs") else m.translate([0, DY, 0])), c, l) for k, (m, c, l) in it.items()}

def logic_items():
    it = {}
    b = bxz(LB["x0"], LB["x1"], LB["z0"], LB["z1"], YB0, YB1)
    for hx, hz in ((73, 116), (137, 116), (73, 160), (137, 160)): b = b - cy(3.2, YB0 - 1, YB1 + 1, hx, hz)
    it["lb_board"] = (b, "#d6b77a", "Logic perfboard 5 x 7 cm (70 x 50 x 1.6)")
    sc_ = None
    for hx, hz in ((73, 116), (137, 116), (73, 160), (137, 160)):
        s = cy(3.0, YB0, YB1, hx, hz, 12) + cy(5.6, YB1, YB1 + 1.6, hx, hz, 16); sc_ = s if sc_ is None else sc_ + s
    it["lb_screws"] = (sc_, "#868e96", "M3 board screws (x4)")
    so = None
    for hx, hz in ((73, 116), (137, 116), (73, 160), (137, 160)):
        s = cy(5.4, 352.4, 363.0, hx, hz, 16); so = s if so is None else so + s
    it["lb_standoffs"] = (so, "#e8590c", "board standoffs (printed in the box)")
    # Pico: USB end faces +X (box USB window), PCB 51 x 21
    px0, px1, pz0, pz1 = 84.0, 135.0, 139.5, 160.5
    it["pico_pcb"] = (bxz(px0, px1, pz0, pz1, 370.5, 371.5) + bxz(108.5, 115.5, 146.5, 153.5, 371.5, 372.4), "#2f9e44", "Raspberry Pi Pico (51 x 21, RP2040)")
    it["pico_usb"] = (bxz(131.5, 136.2, 146.25, 153.75, 371.5, 374.2), "#ced4da", "Pico micro-USB (faces the box USB window, +X)")
    it["pico_sockets"] = (bxz(85.1, 135.9, 139.8, 142.4, 362.0, 370.5) + bxz(85.1, 135.9, 157.6, 160.2, 362.0, 370.5), "#212529", "Pico header sockets (2 x 20 pin)")
    it["tc4420_socket"] = (bxz(96.0, 106.2, 126.5, 134.1, 362.0, 366.5), "#495057", "DIP-8 socket")
    it["tc4420"] = (bxz(96.5, 105.7, 127.1, 133.5, 366.5, 369.8), "#101214", "TC4420EPA gate driver (DIP-8)")
    it["sense_divider"] = (axial(121.5, 127.5, 133.8, 364.0) + axial(116.5, 127.5, 133.8, 364.0), "#e0b050", "Sense divider (R_a + R_b)")
    it["lb_t12v"] = (terminal(*LT["t12"], "x"), "#1c7ed6", "12 V+ / GND input terminal")
    it["lb_tgate"] = (terminal(*LT["tgate"], "x"), "#fcc419", "Gate + GND output terminal")
    it["lb_tsense"] = (terminal(*LT["tsense"], "x"), "#15aabf", "Sense leads terminal")
    it["lb_tr_12v"] = (trace([(80.75, 122.02), (80.75, 125.5), (97.2, 125.5), (97.2, 126.5)]), "#ff922b", "12 V rail trace")
    it["lb_tr_gnd"] = (trace([(80.75, 116.94), (127.75, 116.94)]) + trace([(104.8, 116.94), (104.8, 126.5)]) + trace([(116.5, 116.94), (116.5, 127.5)]), "#343a40", "GND rail trace")
    it["lb_tr_gate"] = (trace([(99.7, 126.5), (99.7, 120.0), (90.75, 120.0), (90.75, 122.02)]), "#fcc419", "TC4420 OUT to gate terminal")
    it["lb_tr_in"] = (trace([(99.7, 134.1), (99.7, 141.1)]), "#40c057", "Pico GPIO to TC4420 IN")
    it["lb_tr_sense"] = (trace([(127.75, 122.02), (121.5, 122.02), (121.5, 127.5)]) + trace([(121.5, 133.8), (121.5, 136.0), (116.5, 136.0), (116.5, 133.8)]) + trace([(119.0, 136.0), (119.0, 141.1)]), "#15aabf", "sense divider to Pico ADC")
    return _lift(it)

def power_items():
    it = {}
    b = bxz(PB["x0"], PB["x1"], PB["z0"], PB["z1"], YB0, YB1)
    holes = ((172.6, 116), (236.6, 116), (172.6, 160), (236.6, 160))
    for hx, hz in holes: b = b - cy(3.2, YB0 - 1, YB1 + 1, hx, hz)
    it["pb_board"] = (b, "#d6b77a", "Power perfboard 5 x 7 cm (70 x 50 x 1.6)")
    sc_ = None; so = None
    for hx, hz in holes:
        s = cy(3.0, YB0, YB1, hx, hz, 12) + cy(5.6, YB1, YB1 + 1.6, hx, hz, 16); sc_ = s if sc_ is None else sc_ + s
        t = cy(5.4, 352.4, 363.0, hx, hz, 16); so = t if so is None else so + t
    it["pb_screws"] = (sc_, "#868e96", "M3 board screws (x4)")
    it["pb_standoffs"] = (so, "#e8590c", "board standoffs (printed in the box)")
    def cap(z0, z1):
        return bxz(174.0, 206.0, z0, z1, 362.0, 389.0) + cy(1.2, 359.5, 362.0, 176.25, (z0 + z1) / 2, 8) + cy(1.2, 359.5, 362.0, 203.75, (z0 + z1) / 2, 8)
    it["pb_cap1"] = (cap(143.0, 161.0), "#fab005", "4.7 uF film capacitor #1 (32 x 18 x 27)")
    it["pb_cap2"] = (cap(118.0, 136.0), "#fab005", "4.7 uF film capacitor #2 (32 x 18 x 27)")
    mos = bxz(212.0, 216.2, 130.0, 146.0, 367.0, 388.0)
    leads = None
    for z in (132.55, 138.0, 143.45):
        s = bxz(213.4, 214.6, z - 0.6, z + 0.6, 362.0, 367.0); leads = s if leads is None else leads + s
    it["pb_mosfet"] = (mos + leads, "#101214", "IRFP250N MOSFET (TO-247)")
    it["pb_mosfet_tab"] = (bxz(216.2, 217.2, 130.0, 146.0, 367.0, 388.0), "#ced4da", "IRFP250N metal tab")
    hs = bxz(217.2, 221.0, 126.0, 150.5, 365.0, 389.0)
    for z0_ in (127.0, 132.5, 138.0, 143.5, 148.5):
        hs = hs + bxz(221.0, 224.5, z0_, z0_ + 1.5, 365.0, 389.0)
    it["pb_heatsink"] = (hs, "#adb5bd", "MOSFET heatsink (plate + 5 fins)")
    it["pb_diode"] = (cy(5.3, 364.0, 371.5, 224.0, 119.5, 20) + cy(1.2, 362.0, 364.0, 224.0, 119.5, 8), "#343a40", "SR5200 Schottky diode (DO-201AD)")
    it["pb_diode_band"] = (cy(5.35, 370.0, 371.5, 224.0, 119.5, 20), "#ced4da", "SR5200 cathode band")
    it["pb_tpsu"] = (terminal(*PT["tpsu"], "x"), "#e03131", "DROK + / - input terminal")
    it["pb_tgate"] = (terminal(*PT["tgate"], "x"), "#fcc419", "Gate + Source/GND input terminal")
    it["pb_tres"] = (terminal(*PT["tres"], "x"), "#f06595", "50 W 10 ohm resistor terminal")
    it["pb_tspark"] = (terminal(*PT["tspark"], "x"), "#7048e8", "Spark output + sense tap terminal")
    it["pb_tr_red"] = (trace([(176.25, 124.5), (176.25, 152.0)]) + trace([(176.25, 124.5), (225.2, 124.5), (225.2, 128.96), (229.75, 128.96)]) + trace([(229.75, 160.04), (225.2, 160.04), (225.2, 134.04), (229.75, 134.04)]) + trace([(229.75, 121.04), (225.2, 121.04), (225.2, 124.5)]) + trace([(224.0, 119.5), (224.0, 124.5)]), "#e03131", "+ rail: PSU + via resistor to cap bank, spark +")
    it["pb_tr_gnd"] = (trace([(203.75, 127.0), (203.75, 154.96), (229.75, 154.96)], y0=362.9) + trace([(214.0, 143.45), (214.0, 154.96)], y0=362.9) + trace([(226.6, 154.96), (226.6, 141.96), (229.75, 141.96)], y0=362.9), "#343a40", "GND: caps -, MOSFET source, PSU -, gate return")
    it["pb_tr_gate"] = (trace([(229.75, 147.04), (211.0, 147.04), (211.0, 132.55), (214.0, 132.55)], y0=363.8), "#fcc419", "gate drive to IRFP250N G")
    it["pb_tr_drain"] = (trace([(214.0, 138.0), (210.0, 138.0), (210.0, 115.96), (229.75, 115.96)], y0=364.7) + trace([(224.0, 115.96), (224.0, 119.5)], y0=364.7), "#7048e8", "IRFP250N drain to spark - and diode anode")
    return _lift(it)

RES = dict(x0=226.5, x1=248.0, y0=358.0, y1=369.0, z0=51.0, z1=91.0)
def external_items():
    it = {}
    r = RES
    body = bxz(r["x0"], r["x1"], 51.0, 91.0, r["y0"], r["y1"]) + bxz(r["x0"], r["x1"], 46.0, 51.0, r["y0"], r["y0"] + 2.0) + bxz(r["x0"], r["x1"], 91.0, 96.0, r["y0"], r["y0"] + 2.0)
    for z in (48.5, 93.5):
        for x in (232.0, 243.0): body = body - cy(4.4, r["y0"] - 1, r["y0"] + 3, x, z, 16)
    for z in (60.0, 70.0, 80.0):   # cooling ribs
        body = body + bxz(r["x0"], r["x1"], z - 1.0, z + 1.0, r["y1"], r["y1"] + 1.5)
    body = body + bxz(248.0, 250.0, 86.0, 90.0, 362.0, 365.0) + bxz(248.0, 250.0, 54.0, 58.0, 364.8, 367.8)
    it["res50w"] = (body, "#868e96", "50 W 10 ohm aluminium-case power resistor")
    so = None
    for z in (48.5, 93.5):
        for x in (232.0, 243.0):
            s = cy(6.0, 350.0, r["y0"], x, z, 16); so = s if so is None else so + s
    it["res_standoffs"] = (so, "#adb5bd", "8 mm stand-offs (resistor off the printed gusset, free air)")
    it["s12"] = (box(-45.0, 40.0, 437.0, 492.0, -5.0, 27.0), "#495057", "12 V 2 A supply (85 x 55 x 32)")
    it["d12"] = (box(-86.0, -50.0, 446.0, 464.0, -5.0, 9.0), "#f08c00", "12 V distribution block (4 outputs)")
    pump = box(-118.0, -82.0, 196.0, 256.0, -5.0, 31.0) + cy(6.0, 256.0, 266.0, -100.0, 14.0, 16).rotate([0, 0, 0])
    it["pump12"] = (pump, "#3b5bdb", "12 V diaphragm pump (60 x 36 x 36)")
    return it

def label_list():
    """(text, anchor xyz, layer, hide_when_layer_visible, colour)"""
    E = "encl"
    DYL = 2.6
    L = [
     ("Logic perfboard 5x7 cm", (72, 361.5, 160), "elec", E, "#e9ecef"),
     ("Raspberry Pi Pico", (110, 372, 160), "elec", E, "#8ce99a"),
     ("Pico USB (faces box window)", (136, 373, 150), "elec", E, "#ced4da"),
     ("TC4420EPA gate driver", (101, 369.8, 130), "elec", E, "#ffd43b"),
     ("Sense divider (R_a + R_b)", (119, 364.5, 130), "elec", E, "#ffa94d"),
     ("12 V+ / GND in", (80.75, 372.8, 119.5), "elec", E, "#74c0fc"),
     ("Gate + GND out", (90.75, 372.8, 119.5), "elec", E, "#ffd43b"),
     ("Sense leads", (127.75, 372.8, 119.5), "elec", E, "#66d9e8"),
     ("Power perfboard 5x7 cm", (171, 361.5, 160), "elec", E, "#e9ecef"),
     ("4.7 uF film cap #1", (190, 389, 152), "elec", E, "#ffe066"),
     ("4.7 uF film cap #2", (190, 389, 127), "elec", E, "#ffe066"),
     ("IRFP250N + heatsink", (222, 389, 138), "elec", E, "#ced4da"),
     ("SR5200 diode", (224, 371.5, 119.5), "elec", E, "#e9ecef"),
     ("DROK + / - in", (229.75, 372.8, 157.5), "elec", E, "#ff8787"),
     ("Gate + S/GND in", (229.75, 372.8, 144.5), "elec", E, "#ffd43b"),
     ("To 10 ohm resistor", (229.75, 372.8, 131.5), "elec", E, "#faa2c1"),
     ("Spark out + sense tap", (229.75, 372.8, 118.5), "elec", E, "#b197fc"),
     ("50 W 10 ohm resistor (on gusset, free air)", (237, 369, 71), "elec", None, "#faa2c1"),
     ("DROK 0-60 V 8 A PSU", (160, 467, 30), "elec", None, "#dee2e6"),
     ("12 V 2 A supply", (0, 470, 27), "elec", None, "#ffa94d"),
     ("12 V distribution block", (-68, 455, 9), "elec", None, "#ffa94d"),
     ("12 V pump", (-100, 226, 31), "elec", None, "#91a7ff"),
     ("Uno + CNC Shield V3", (0, 392, 33), "elec", None, "#74c0fc"),
     ("X motor NEMA17 (34 mm)", (-30, 330, 194), "elec", None, "#dee2e6"),
     ("Y motor NEMA17 (48 mm)", (10, -36, 66), "elec", None, "#dee2e6"),
    ]
    return [(t, (p[0], p[1] + (DYL if (h == E and p[1] < 395) else 0.0), p[2]), g, h, c) for (t, p, g, h, c) in L]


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
