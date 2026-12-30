"""Rev 3.2: internal electronics of the Logic and Power enclosures, external resistor, 12 V supply/distribution, pump, label anchors.
World frame: X right, Y rear, Z up. Boxes are vertical: the board plane is X-Z, board top surface at Y 362.0, components grow to +Y."""
import sys, math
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
# Rev 3.3: the Power board is turned 180 deg in its box so ALL its pads face the Logic box (-X wall) and the lane between the boxes.
RX, RZ = 409.2, 276.0
def rot(m): return m.rotate([0, 180, 0]).translate([RX, 0, RZ])
PT = dict(tpsu=(175.7, 113.42), tsense=(175.7, 126.42), tgate=(175.7, 139.42), tspark=(175.7, 152.42))   # pins at X 179.45, Z z0+2.54 / z0+7.62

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
    it["pb_cap1"] = (rot(cap(143.0, 161.0)), "#fab005", "4.7 uF film capacitor #1 (32 x 18 x 27)")
    it["pb_cap2"] = (rot(cap(118.0, 136.0)), "#fab005", "4.7 uF film capacitor #2 (32 x 18 x 27)")
    mos = bxz(212.0, 216.2, 130.0, 146.0, 367.0, 388.0)
    leads = None
    for z in (132.55, 138.0, 143.45):
        s = bxz(213.4, 214.6, z - 0.6, z + 0.6, 362.0, 367.0); leads = s if leads is None else leads + s
    it["pb_mosfet"] = (rot(mos + leads), "#101214", "IRFP250N MOSFET (TO-247)")
    it["pb_mosfet_tab"] = (rot(bxz(216.2, 217.2, 130.0, 146.0, 367.0, 388.0)), "#ced4da", "IRFP250N metal tab")
    hs = bxz(217.2, 221.0, 126.0, 150.5, 365.0, 389.0)
    for z0_ in (127.0, 132.5, 138.0, 143.5, 148.5):
        hs = hs + bxz(221.0, 224.5, z0_, z0_ + 1.5, 365.0, 389.0)
    it["pb_heatsink"] = (rot(hs), "#adb5bd", "MOSFET heatsink (plate + 5 fins)")
    it["pb_diode"] = (rot(cy(5.3, 364.0, 371.5, 219.5, 119.5, 20) + cy(1.2, 362.0, 364.0, 219.5, 119.5, 8)), "#343a40", "SR5200 Schottky diode (DO-201AD)")
    it["pb_diode_band"] = (rot(cy(5.35, 370.0, 371.5, 219.5, 119.5, 20)), "#ced4da", "SR5200 cathode band")
    it["pb_tpsu"] = (terminal(*PT["tpsu"], "x"), "#e03131", "HV in (resistor lug 2) + DROK - GND terminal")
    it["pb_tsense"] = (terminal(*PT["tsense"], "x"), "#15aabf", "Sense tap terminal (+HV / drain)")
    it["pb_tgate"] = (terminal(*PT["tgate"], "x"), "#fcc419", "Gate + Source/GND input terminal")
    it["pb_tspark"] = (terminal(*PT["tspark"], "x"), "#7048e8", "Spark out terminal (+HV red / drain black)")
    X = 179.45
    # nets (board-side decoration): HV, GND, gate, drain, sense taps
    it["pb_tr_red"] = (trace([(232.95, 124.0), (232.95, 149.0)]) + trace([(232.95, 124.0), (232.95, 114.4), (X, 114.4), (X, 115.96)]) + trace([(232.95, 149.0), (232.95, 154.96), (X, 154.96)]) + trace([(232.95, 154.96), (232.95, 154.96)]), "#e03131", "+HV: caps +, HV in pad, spark + pad, diode banded end")
    it["pb_tr_gnd"] = (trace([(205.45, 124.0), (205.45, 149.0)], y0=362.9) + trace([(205.45, 124.0), (205.45, 121.04), (173.9, 121.04), (173.9, 141.96), (X, 141.96)], y0=362.9) + trace([(195.2, 132.55), (195.2, 121.04)], y0=362.9) + trace([(173.9, 121.04), (X, 121.04)], y0=362.9), "#343a40", "GND: caps -, MOSFET source, DROK - pad, gate return pad")
    it["pb_tr_gate"] = (trace([(195.2, 143.45), (195.2, 147.04), (X, 147.04)], y0=363.8), "#fcc419", "gate drive to IRFP250N G")
    it["pb_tr_drain"] = (trace([(195.2, 138.0), (199.0, 138.0), (199.0, 162.0), (X, 162.0), (X, 160.04)], y0=364.7) + trace([(199.0, 138.0), (199.0, 134.04), (X, 134.04)], y0=364.7) + trace([(189.7, 156.5), (189.7, 162.0)], y0=364.7), "#7048e8", "IRFP250N drain to spark - pad, diode plain end and sense -")
    it["pb_tr_sense"] = (trace([(X, 128.96), (177.0, 128.96), (177.0, 154.96)], y0=364.7), "#15aabf", "sense + tap to the +HV rail")
    return _lift(it)

RES = dict(x0=226.5, x1=248.0, y0=358.0, y1=369.0, z0=51.0, z1=91.0)
RESH = dict(L=50.0, W=15.5, H=15.0)
def res_local():
    """RX24 50 W 10 ohm, local frame: body centre at the origin, mounting plane z = 0, length along x. Ears on the diagonal (-20,-10.75) / (+20,+10.75), lugs at x = +-(25..36)."""
    body = box(-25.0, 25.0, -7.75, 7.75, 0.0, 15.0)
    for (ex, ey) in ((-20.0, -10.75), (20.0, 10.75)):
        sg = 1 if ey > 0 else -1
        y0, y1 = sorted((sg * 7.0, sg * 15.25))
        body = body + box(ex - 4.5, ex + 4.5, y0, y1, 0.0, 2.0) + cyl_z(9.0, 0.0, 2.0, ex, ey, 32)
    for (ex, ey) in ((-20.0, -10.75), (20.0, 10.75)):
        body = body - cyl_z(M3, -1.0, 3.0, ex, ey, 32)
    lugs = None
    for sg in (-1, 1):
        x0, x1 = sorted((sg * 25.0, sg * 36.0))
        l = box(x0, x1, -2.5, 2.5, 7.0, 8.0) - cyl_z(3.2, 6.0, 9.0, sg * 33.0, 0.0, 24)
        lugs = l if lugs is None else lugs + l
    return body, lugs
def res_world(m): return m.rotate([0, 0, RES_TH]).translate([RES_C[0], RES_C[1], RES_C[2]])
def res_pt(x, y, z=0.0):
    """local point -> world (for cable end points)"""
    c, s_ = math.cos(math.radians(RES_TH)), math.sin(math.radians(RES_TH))
    return (RES_C[0] + x * c - y * s_, RES_C[1] + x * s_ + y * c, RES_C[2] + z)
BOX_SH = (-6.0, -10.0, -24.0)   # Logic / Power electronics were drawn in the old design frame; the scene moves them by BOX_SHIFT
def external_items():
    it = {}
    body, lugs = res_local()
    it["res50w"] = (res_world(body + lugs), "#d4a017", "RX24 50 W 10 ohm aluminium-case resistor (gold), slanted 28.3 deg on the bar_Rr 2020")
    sc_ = None; tn = None
    for (ex, ey) in ((-20.0, -10.75), (20.0, 10.75)):
        px, py, _ = res_pt(ex, ey)
        s = cyl_z(3.0, 14.0, 22.0, px, py, 16) + cyl_z(5.5, 22.0, 24.3, px, py, 20); sc_ = s if sc_ is None else sc_ + s
        t = box(px - 5.0, px + 5.0, py - 3.0, py + 3.0, 14.0, 16.4) - cyl_z(3.0, 13.0, 17.0, px, py, 16); tn = t if tn is None else tn + t
    it["res_screws"] = (sc_, "#868e96", "M3 x 8 screws (x2) into the bar_Rr top T-slot")
    it["res_tnuts"] = (tn, "#adb5bd", "M3 sliding T-nuts (x2) in the 6 mm T-slot")
    # Rev 3.3b: the box bases carry their own 5 mm T-bracket (bolts + T-nuts are added by scene_rev3 from rev33_parts.BRK)
    it["s12"] = (box(-45.0, 40.0, 437.0, 492.0, -5.0, 27.0), "#495057", "12 V 2 A supply (85 x 55 x 32)")
    # Rev 3.3: 12 V distribution = two 5-port Wago 221-415 lever nuts stacked (+12 V low, GND high); ports face -Y, 6 mm pitch
    WX0, WX1 = -100.0, -70.0
    it["w221p"] = (box(WX0, WX1, 446.0, 464.0, -5.0, 3.5), "#ced4da", "Wago 221-415 5-port lever nut, +12 V (30 x 18 x 8.5, translucent)")
    it["w221g"] = (box(WX0, WX1, 446.0, 464.0, 6.0, 14.5), "#ced4da", "Wago 221-415 5-port lever nut, GND (30 x 18 x 8.5, translucent)")
    lp = None; lg = None
    for k in range(5):
        px = WX0 + 3.0 + 6.0 * k
        a = box(px - 2.6, px + 2.6, 449.0, 461.0, 3.5, 5.0); b = box(px - 2.6, px + 2.6, 449.0, 461.0, 14.5, 16.0)
        lp = a if lp is None else lp + a; lg = b if lg is None else lg + b
    it["w221p_lev"] = (lp, "#f08c00", "Wago +12 V levers (orange, 5)")
    it["w221g_lev"] = (lg, "#f08c00", "Wago GND levers (orange, 5)")
    it["w221_spacers"] = (box(WX0, WX1, 446.0, 449.0, 3.5, 6.0) + box(WX0, WX1, 461.0, 464.0, 3.5, 6.0), "#adb5bd", "2.5 mm spacer strips (GND nut is taped on top of the +12 V nut)")
    pump = box(-118.0, -82.0, 196.0, 256.0, -5.0, 31.0) + cy(6.0, 256.0, 266.0, -100.0, 14.0, 16).rotate([0, 0, 0])
    it["pump12"] = (pump, "#3b5bdb", "12 V diaphragm pump (60 x 36 x 36)")
    return it


def label_list():
    """(text, anchor xyz, layer, hide_when_layer_visible, colour)"""
    E = "encl"
    DYL = 2.6
    X = PAD_X
    L = [
     ("Logic perfboard 5x7 cm", (72, 361.5, 160), "elec", E, "#e9ecef"),
     ("Raspberry Pi Pico", (110, 372, 160), "elec", E, "#8ce99a"),
     ("Pico USB (faces box window)", (136, 373, 150), "elec", E, "#ced4da"),
     ("TC4420EPA gate driver", (101, 369.8, 130), "elec", E, "#ffd43b"),
     ("Sense divider (R_a + R_b)", (119, 364.5, 130), "elec", E, "#ffa94d"),
     ("12 V+ / GND in", (80.75, 372.8, 119.5), "elec", E, "#74c0fc"),
     ("Gate + GND out", (90.75, 372.8, 119.5), "elec", E, "#ffd43b"),
     ("Sense leads", (127.75, 372.8, 119.5), "elec", E, "#66d9e8"),
     ("Power perfboard 5x7 cm (turned 180 deg: pads face the Logic box)", (238.2, 361.5, 116), "elec", E, "#e9ecef"),
     ("4.7 uF film cap #1", (219.2, 389, 124), "elec", E, "#ffe066"),
     ("4.7 uF film cap #2", (219.2, 389, 149), "elec", E, "#ffe066"),
     ("IRFP250N + heatsink", (187.2, 389, 138), "elec", E, "#ced4da"),
     ("SR5200 diode", (189.7, 371.5, 156.5), "elec", E, "#e9ecef"),
     ("HV in (resistor lug 2) + DROK - GND", (X, 372.8, 118.5), "elec", E, "#ff8787"),
     ("Sense tap", (X, 372.8, 131.5), "elec", E, "#66d9e8"),
     ("Gate + S/GND in", (X, 372.8, 144.5), "elec", E, "#ffd43b"),
     ("Spark out (+HV red, drain black)", (X, 372.8, 157.5), "elec", E, "#b197fc"),
     ("RX24 50 W 10 ohm resistor (on the bar_Rr 2020 heatsink)", (160, 330, 40), "elec", None, "#faa2c1"),
     ("DROK 0-60 V 8 A PSU", (160, 467, 30), "elec", None, "#dee2e6"),
     ("12 V 2 A supply", (0, 470, 27), "elec", None, "#ffa94d"),
     ("12 V distribution: 2 x Wago 221-415 lever nuts (+12 V low, GND high)", (-85, 455, 18), "elec", None, "#ffa94d"),
     ("12 V pump", (-100, 226, 31), "elec", None, "#91a7ff"),
     ("Arduino Uno R3", (-20, 370, 8), "elec", E, "#74c0fc"),
     ("CNC Shield V3", (-20, 370, 20), "elec", E, "#74c0fc"),
     ("A4988 + heatsink (X)", (-7.5, 393, 36), "elec", E, "#ff8787"),
     ("A4988 + heatsink (Y)", (9.5, 393, 36), "elec", E, "#ff8787"),
     ("12-36 V blue terminal", (-31.5, 394, 31), "elec", E, "#ffa94d"),
     ("Uno USB-B", (-44, 410, 14), "elec", E, "#ced4da"),
     ("X motor NEMA17 (34 mm)", (-30, 330, 194), "elec", None, "#dee2e6"),
     ("Y motor NEMA17 (48 mm)", (10, -36, 66), "elec", None, "#dee2e6"),
    ]
    out = []
    for i, (t, p, g, h, c) in enumerate(L):
        q = (p[0], p[1] + (DYL if (h == E and 340 < p[1] < 395 and p[0] > 20) else (-0.0)), p[2])
        if i < 17: q = (q[0] + BOX_SH[0], q[1] + BOX_SH[1], q[2] + BOX_SH[2])      # box-frame labels move with the boxes
        out.append((t, q, g, h, c))
    return out


def cable_labels():
    return [
     ("DROK + / - twisted pair (over the PSU) to the resistor", (215.0, 358.0, 56.0), "cables", None, "#ff8787"),
     ("Resistor lug 2 + DROK - twisted pair up to the Power Box", (130.0, 367.6, 56.0), "cables", None, "#faa2c1"),
     ("Gate + GND twisted pair, straight across the lane", (148.8, 367.6, 117.0), "cables", None, "#ffd43b"),
     ("Sense pair, straight across the lane", (148.8, 367.6, 103.0), "cables", None, "#66d9e8"),
     ("Spark + (red) to workpiece clamp, - (black) to upper wire guide", (265.0, 376.0, 82.0), "cables", None, "#ff8787"),
     ("12 V to Logic Board (TC4420 supply)", (-20.0, 367.6, 188.0), "cables", None, "#ffa94d"),
     ("12 V to CNC Shield V3 blue terminal", (-62.0, 420.0, 4.0), "cables", None, "#ffa94d"),
     ("12 V to pump", (-80.0, 340.0, 4.0), "cables", None, "#ffa94d"),
     ("12 V to worm gear motor (bow rides the C-frame)", (-72.0, 300.0, 70.0), "cables", None, "#ffa94d"),
     ("X stepper cable (green, from Shield X header)", (-53.0, 348.5, 110.0), "cables", None, "#8ce99a"),
     ("Y stepper cable (blue, from Shield Y header)", (-57.0, 150.0, 36.0), "cables", None, "#74c0fc"),
    ]
