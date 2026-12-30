"""Rev 3.7 unified 3-board vertical enclosure (standalone; does not touch build_rev3.py / MANIFEST.md).
World frame: X right, Y rear, Z up. Mounted on the REAR (+Y) faces of both rear vertical 2020 columns.
the designer's measured column spacing: ~110 mm clear gap, ~76-77 mm from the frame edges.
  col_L = [75.0, 95.0], col_R = [205.0, 225.0]  -> gap 110.0, edge distance 75.0 (used here)
  col_L = [76.0, 96.0], col_R = [204.0, 224.0]  -> gap 108.0, edge distance 76.0 (covered by the +-3 mm horizontal mount slots)
Boards, all with long sides vertical, side by side along X, components facing +Y (rear, toward the lid):
  Logic perfboard 70 x 50      on the -X (X motor) side
  Power perfboard 70 x 50      in the middle
  Arduino Uno + CNC Shield V3  68.6 x 53.3 on the +X (Y motor) side, USB-B end DOWN (-Z) (: flipped 180 deg)
Print: base with the back plate on the bed (+Y up), lid outer face on the bed. All wall openings are notches open to the rim.
"""
import sys, math, hashlib, json
sys.path.insert(0, "project files")
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection, JoinType
from r3_lib import *

OUTD = "project files"
import os; os.makedirs(OUTD, exist_ok=True)

# ---------------- columns (the designer's real spacing) ----------------
COL_L = (75.0, 95.0); COL_R = (205.0, 225.0)
COLC = (85.0, 215.0)                 # column centre X = rear T-slot centre
FRAME_REAR_Y = 340.0                 # rear faces of columns / beam / bar_Rr
TPLATE_TOP_Z = 60.0                  # rear lower T-plates occupy Y 340..345, Z 0..60

# ---------------- enclosure envelope ----------------
WALL, BACK_T, PART_T, LID_T = 2.8, 3.2, 2.4, 2.8
X0, X1 = 60.0, 240.0                 # outer X (180.0 wide)
Z0, Z1 = 62.0, 148.0                 # outer Z (86.0 tall): above rear T-plates (60), below carriage skirt (149.5)
Y0 = FRAME_REAR_Y                    # back face
Y_IN = Y0 + BACK_T                   # 343.2 cavity floor (back plate inner face)
SO_H = 10.0                          # Rev 3.8z5: standoff height, was 6.0
SO_SHIFT = SO_H - 6.0                # original board, port, PWM and lid shift; Rev 3.8z9 depth is independent
BD_Y0 = Y_IN + SO_H                  # 353.2 Uno back face; fixed reference for unchanged enclosure features
PERF_SO_H = 12.0                     # Rev 3.8z6: Logic and Power only; enclosure depth unchanged
PERF_Y0 = Y_IN + PERF_SO_H            # 355.2 Logic and Power back faces
BD_T = 1.6
COMP_H = 39.2                        # Rev 3.8z9: Uno envelope 36.0 + 5.0 wire bend = 41.0; total to rim 42.2
CLR = 3.0
DEPTH_ADDED = 10.0                   # Rev 3.8z9: boards, standoffs and PWM controller stay fixed
RIM = BD_Y0 + COMP_H + CLR           # 395.4 open rim
Y_LID = RIM + LID_T                  # 398.2 lid outer face
UNO_STACK_H = 36.0                   # the designer's measurement from the bottom of the Uno PCB
UNO_WIRE_H = 5.0                     # additional wire-bend allowance above the stack

IX0, IX1 = X0 + WALL, X1 - WALL      # 62.8 .. 237.2
IZ0, IZ1 = Z0 + WALL, Z1 - WALL      # 64.8 .. 145.2

# ---------------- bays (internal X) ----------------
LOGIC_W, POWER_W, UNO_W = 50.0, 50.0, 53.34
LB = (65.0, 115.0)                                   # logic board X
P_A = (117.4, 119.8)                                 # partition A
PB = (122.0, 172.0)                                  # power board X
P_B = (174.4, 176.8)                                 # partition B
UB = (179.0, 179.0 + UNO_W)                           # uno board X 179.0 .. 232.34
# vertical placement
LB_Z = (67.5, 137.5)                                 # logic / power boards 70 tall
UB_Z = (68.0, 136.58)                                # uno 68.58 tall, USB-B shell reaches ~61.7 (: USB-B end DOWN)
UNO_FLIP = True                           # : Uno + CNC Shield rotated 180 deg about the bay centre (205.67, 102.29)
USB_CX = UB[0] + 38.1                                 # USB-B centre: board y 38.1 from the y=0 edge, y=0 edge now at -X (179.0) -> 217.1
USB_SILL_Z = 66.58                        # : bottom-wall USB notch sill, mirror of the old top sill Z 138.0 about Z 102.29
USB_W = 20.0                              # : 20.0 wide so a USB-B plug hood seats straight in
USB_FLOOR_Y = BD_Y0 - 0.2                       # : notch floor reaches the board back face (PCB front 350.8, USB-B Y 350.8..361.7)
# Rev 3.8z2: Pico micro-USB exits through the top wall (+Z), aligned with the designer's photo.
# Viewed from the lid, the column-03 / A-X edge is toward X 65. USB centre is 15.5 mm inward from that edge;
# the designer's 11 mm measurement is the near side of the plug. Connector Y 360.3..363.0 (centre 361.65).
PICO_CY = PERF_Y0 + 12.45
PICO_FLOOR_Y = PICO_CY - 9.0 / 2
PICO_PERF_EDGE_X = LB[0]
PICO_CX = 80.5
PICO_PLUG_NEAR_X = PICO_PERF_EDGE_X + 11.0
# Photo estimate: connector mouth about 4.5 mm inside the perfboard top edge, slightly beyond row A.
# Centred 24-row grid: row A = 137.5 - (70 - 23*2.54)/2 = 131.71.
PICO_MOUTH_Z = 133.0
PICO_CZ = PICO_MOUTH_Z - 5.6 / 2
PICO_PCB_Z1 = PICO_MOUTH_Z - 2.5          # Pico PCB; pins on rows B..U
PICO_W = 12.0

def slot_y(d, w, L, y0, y1, xc, zc, axis="x"):
    """rounded slot through a plate normal to Y; axis = direction of the slot length"""
    r = w / 2.0; h = (L - w) / 2.0
    if axis == "x":
        m = box(xc - h, xc + h, y0, y1, zc - r, zc + r)
        return m + cyl_y(w, y0, y1, xc - h, zc) + cyl_y(w, y0, y1, xc + h, zc)
    m = box(xc - r, xc + r, y0, y1, zc - h, zc + h)
    return m + cyl_y(w, y0, y1, xc, zc - h) + cyl_y(w, y0, y1, xc, zc + h)

def notch_z(xc, w, z_from, z_to, y_floor):
    """rectangular notch in a horizontal (top/bottom) wall, open toward the rim (+Y)"""
    return box(xc - w / 2, xc + w / 2, y_floor, RIM + 1.0, min(z_from, z_to), max(z_from, z_to))

def notch_x(zc, w, x_from, x_to, y_floor):
    return box(min(x_from, x_to), max(x_from, x_to), y_floor, RIM + 1.0, zc - w / 2, zc + w / 2)

def gable_notch_top(xc, w, z_sill, y_floor):
    """USB-B window in the top wall: straight sides from sill, 45 deg gable pointing -Y? No: printed +Y up, so the
    notch is open to the rim; the closed end (toward the back plate) gets a 45 deg roof in the print = gable toward -Y is fine
    because the notch walls are vertical in print. Use a plain rectangle with rounded inner corners."""
    return notch_z(xc, w, z_sill, Z1 + 1.0, y_floor)

# ---------------- ports ----------------
PORTS = {
    # top wall (+Z), notches open to the rim
    "xstep":  dict(wall="top", c=70.0, w=11.0, depth=9.0, label="X stepper 4-core + take-up gearmotor 2 wires"),    # : 6.5 wide for the 4-core stepper cable;  inside: widened to 11.0 for the 4-core cable + 2 take-up gearmotor wires
    "xhar":   dict(wall="top", c=150.0, w=11.5, depth=9.0, label="X carriage + spark leads: workpiece (+), nozzle (-), take-up 12 V"),   # : 11.5 wide for 4 wires side by side (~10.0)
    # bottom wall (-Z)
    "pwr":    dict(wall="bot", c=118.6, w=22.0, depth=9.0, label="Power entry: 12 V + pump (left of P_A) & 60 V DROK (right of P_A)"),   # : merged v12_pump (X 90) + hv (X 147), centred on divider P_A
    "usb":    dict(wall="bot", c=USB_CX, w=USB_W, depth=USB_SILL_Z - Z0, floor=USB_FLOOR_Y, label="USB-B (Uno), plug in from below"),
    # side walls
    "ystep":  dict(wall="right", c=122.0, w=11.0, depth=9.0, floor=RIM - 9.0, label="Y stepper 4-core + 2 limit switch pairs"),   # : aligned with the Y driver motor header (about Z 121.8); was Z 86.0, 6.5 wide. Widened for future limit switches. Floor Y 372.4, 3.4 pinch gap
    "pico":   dict(wall="top", c=PICO_CX, w=PICO_W, depth=WALL, floor=PICO_FLOOR_Y, label="Pico micro-USB (logic, troubleshooting), merged with X stepper slot"),   # Rev 3.8z2: left wall restored; a separate 12.0 notch would overlap xstep by 1.0
}
PART_TOP = RIM - 12.0                    # : both dividers lowered 12.0 from the rim across their full height (Y 369.4)

MOUNT_Z = (76.0, 118.0)                  # 2 bolts per column into the column rear T-slot
MOUNT_SLOT_L = 9.4                      # 3.4 wide x 9.4 long -> +-3.0 mm X adjustment

def board_holes():
    # Rev 3.8z4: the designer measured 70 x 50 perfboard holes at 64 x 40.5 centre to centre.
    lg = [(LB[0] + 4.75, LB_Z[0] + 3.0), (LB[0] + 45.25, LB_Z[0] + 3.0), (LB[0] + 4.75, LB_Z[0] + 67.0), (LB[0] + 45.25, LB_Z[0] + 67.0)]
    pw = [(PB[0] + 4.75, LB_Z[0] + 3.0), (PB[0] + 45.25, LB_Z[0] + 3.0), (PB[0] + 4.75, LB_Z[0] + 67.0), (PB[0] + 45.25, LB_Z[0] + 67.0)]
    # Uno holes, official: (13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56); local x along 68.58 (USB end x=0 -> top), local y along 53.34
    un = []
    for (hx, hy) in ((13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56)):
        if UNO_FLIP:   # : 180 deg about the bay centre
            un.append((UB[0] + hy, UB_Z[0] + hx))
        else:
            un.append((UB[1] - hy, UB_Z[1] - hx))
    return lg, pw, un

# Lid screws: 4 x M3 into dia 6.0 bosses tucked into the band above the boards (top wall inner face Z 145.2).
# Logic / Power board tops sit at Z 137.5, Uno top at 136.6, USB-B shell spans X 188.2..200.2 up to Z 142.9.
# : +X boss moved 226.0 -> 234.2 so it clears the Uno barrel jack (X 218.94..228.94) by 2.26 mm;
# 183.5 -> 180.6 so the widened 20 mm USB-B notch (X 184.24..204.24) does not cut that boss (1.4 mm left).
#  fix: Logic-bay top lid screw moved 90.0 -> 81.0 so the internal PWM board fits wholly in the Logic bay
# Rev 3.8z2: 81.0 -> 124.0, nearest clear top-band position +X of Partition A and its Z139 divider slot.
# Rev 3.8z3: 124.0 -> 132.0 to clear the reversed PWM controller and its right retaining tab.
# Rev 3.8z3 final: two lid screws at the top and two at the bottom, carried by the divider T-junctions.
# Partition B top and bottom are centred on the T. Partition A bottom moves inward along the divider
# to leave the bottom power entry open. Partition A top moves +X along the top wall past the PWM pocket and its tab.
# Wall-side centres are 2.0 mm inside the wall, so each 6.0 mm boss overlaps the wall by 1.0 mm.
LID_SCREWS = [
    (125.0 + 2.0 + 3.5 + 0.5, IZ1 - 2.0),   # A top: 131.0, 143.2
    (sum(P_B) / 2, IZ1 - 2.0),              # B top: 175.6, 143.2
    (sum(P_A) / 2, Z0 + 9.0 + 3.0),         # A bottom: 118.6, 74.0
    (sum(P_B) / 2, IZ0 + 2.0),              # B bottom: 175.6, 66.8
]
LID_BOSS_D = 7.0
LID_BOSS_LOWER_D = 6.0              # bottom bosses stay narrower beside the circuit boards
BOARD_BOSS_D = 7.0
M3_PILOT_D = 2.6                    # printed ABS; screw directly into the printed holes
M3_PILOT_CHAMFER = 0.4
LID_PILOT_DEPTH = 10.0
BOARD_PILOT_DEPTH = 8.0             # Rev 3.8z5: within the 10.0 standoff, 2.0 above the back plate
BOARD_ROOT_R = 1.0                  # concave root fillet at the back plate

def m3_pilot(x, z, top, depth):
    r = M3_PILOT_D / 2
    c = M3_PILOT_CHAMFER
    hole = cyl_y(M3_PILOT_D, top - depth, top + 0.1, x, z, 96)
    cone = Manifold.cylinder(c + 0.1, r, r + c + 0.1, 96).rotate([-90, 0, 0]).translate([x, top - c, z])
    return hole + cone

PERF_ROOT_R = 1.5

def board_standoff(x, z, perf=False):
    # 7.0 mm standoff with a concave root fillet; no overhang when printed back plate down.
    r = BOARD_BOSS_D / 2
    f = PERF_ROOT_R if perf else BOARD_ROOT_R
    height = PERF_SO_H if perf else SO_H
    pts = [(0.0, -0.01), (r + f, -0.01), (r + f, 0.0)]
    for t in np.linspace(0.0, math.pi / 2, 9)[1:]:
        pts.append((r + f - f * math.sin(t), f - f * math.cos(t)))
    pts += [(r, height), (0.0, height)]
    return Manifold.revolve(CrossSection([pts]), 96).rotate([-90, 0, 0]).translate([x, Y_IN, z])

def lid_boss(x, z):
    if z < (IZ0 + IZ1) / 2:
        # Narrow beside the boards; expand at 45 degrees below the 10 mm pilot.
        y0 = RIM - LID_PILOT_DEPTH - 1.5
        h = (LID_BOSS_D - LID_BOSS_LOWER_D) / 2
        lower = cyl_y(LID_BOSS_LOWER_D, Y_IN - 0.01, y0 + 0.01, x, z, 96)
        taper = Manifold.cylinder(h, LID_BOSS_LOWER_D / 2, LID_BOSS_D / 2, 96).rotate([-90, 0, 0]).translate([x, y0, z])
        upper = cyl_y(LID_BOSS_D, y0 + h - 0.01, RIM, x, z, 96)
        return lower + taper + upper
    return cyl_y(LID_BOSS_D, Y_IN - 0.01, RIM, x, z, 96)
# : Uno bay vents re-centred over the flipped A4988 heatsinks (X 210.5..219.5, Z 87.5..96.5 and 106.5..115.5)
UNO_VENT_X = (209.0, 215.0, 221.0)
UNO_VENT_Z = (86.0, 117.0)

def build_base():
    m = box(X0, X1, Y0, RIM, Z0, Z1)
    m -= box(IX0, IX1, Y_IN, RIM + 1.0, IZ0, IZ1)
    # partitions:  lowered 12.0 mm below the rim over their full height (replaces the 8 mm jumper notches)
    for (a, b) in (P_A, P_B):
        m += box(a, b, Y_IN - 0.01, PART_TOP, IZ0 - 0.01, IZ1 + 0.01)
    # board standoffs
    lg, pw, un = board_holes()
    for (x, z) in lg + pw:
        m += board_standoff(x, z, perf=True)
    for (x, z) in un:
        m += board_standoff(x, z)
    # column mount slots (horizontal, through back plate)
    for cx in COLC:
        for z in MOUNT_Z:
            m -= slot_y(3.4, 3.4, MOUNT_SLOT_L, Y0 - 1, Y_IN + 1, cx, z, "x")
    # ports
    for k, p in PORTS.items():
        if p["wall"] == "top":
            if k == "pico":
                m -= notch_z(p["c"], p["w"], IZ1 - 0.1, Z1 + 1, PICO_FLOOR_Y)
            else:
                m -= notch_z(p["c"], p["w"], Z1 - p["depth"], Z1 + 1, RIM - p["depth"] - 0.0 if k != "usb" else USB_FLOOR_Y)
        elif p["wall"] == "bot":
            m -= notch_z(p["c"], p["w"], Z0 - 1, Z0 + p["depth"], p.get("floor", RIM - 12.0))
        elif p["wall"] == "right":
            m -= notch_x(p["c"], p["w"], X1 - p["depth"], X1 + 1, p.get("floor", RIM - 12.0))
        elif p["wall"] == "left":
            m -= notch_x(p["c"], p["w"], X0 - 1, X0 + p["depth"], p.get("floor", PICO_FLOOR_Y))
    # lid screw bosses in the 4 outer corners + 4 on the top/bottom walls at the partitions
    for (x, z) in LID_SCREWS:
        m += lid_boss(x, z)
    for (x, z) in LID_SCREWS:
        m -= m3_pilot(x, z, RIM, LID_PILOT_DEPTH)
    return m

def build_lid():
    m = box(X0, X1, RIM, Y_LID, Z0, Z1)
    # locating lip inside the cavity, 2.0 mm deep, 1.2 mm clearance to walls
    lip = box(IX0 + 0.3, IX1 - 0.3, RIM - 2.0, RIM + 0.01, IZ0 + 0.3, IZ1 - 0.3)
    lip -= box(IX0 + 2.3, IX1 - 2.3, RIM - 2.1, RIM + 0.1, IZ0 + 2.3, IZ1 - 2.3)
    # : partitions now stop 12.0 below the rim, so the lip runs continuously across them (no partition reliefs)
    # lip must not block port notches or jumper notches: cut notch footprints
    for k, p in PORTS.items():
        if p["wall"] == "top":
            lip -= box(p["c"] - p["w"] / 2 - 0.5, p["c"] + p["w"] / 2 + 0.5, RIM - 2.1, RIM + 0.1, IZ1 - 3, Z1)
        elif p["wall"] == "bot":
            lip -= box(p["c"] - p["w"] / 2 - 0.5, p["c"] + p["w"] / 2 + 0.5, RIM - 2.1, RIM + 0.1, Z0, IZ0 + 3)
        elif p["wall"] == "right":
            lip -= box(IX1 - 3, X1, RIM - 2.1, RIM + 0.1, p["c"] - p["w"] / 2 - 0.5, p["c"] + p["w"] / 2 + 0.5)
        elif p["wall"] == "left":
            lip -= box(X0, IX0 + 3, RIM - 2.1, RIM + 0.1, p["c"] - p["w"] / 2 - 0.5, p["c"] + p["w"] / 2 + 0.5)
    for (x, z) in LID_SCREWS:
        lip -= cyl_y(LID_BOSS_D + 0.6, RIM - 2.1, RIM + 0.1, x, z, 32)
    m += lip
    # vents over the power bay (vertical slots) and uno bay (A4988 heatsinks)
    for i in range(6):
        x = PB[0] + 6.0 + i * 7.6
        m -= box(x - 1.4, x + 1.4, RIM - 3, Y_LID + 1, 84.0, 126.0)
    for x in UNO_VENT_X:
        m -= box(x - 1.4, x + 1.4, RIM - 3, Y_LID + 1, UNO_VENT_Z[0], UNO_VENT_Z[1])
    for (x, z) in LID_SCREWS:
        m -= cyl_y(3.4, RIM - 3, Y_LID + 1, x, z, 24)
    m = add_busbar(m)
    return m

# ---------------- : internal 12 V stud busbar on the Logic side (-X) of the lid ----------------
# Two M3 studs (+12V top, GND bottom) on the inner (-Y) face of the lid, pointing inward (-Y).
# M3 socket-cap bolts enter from the OUTER (+Y) face; the cap heads sit in recessed counterbores under electrical tape.
BUS_X = 74.0                #  inside: moved from 90.0 toward the -X left wall to clear the internal PWM controller
BUS_Z_GND = 83.0            # lower post (GND)
BUS_Z_12V = 124.0           # upper post (+12V), 41.0 centre-to-centre
BUS_POSTS = (("+12V", BUS_Z_12V), ("GND", BUS_Z_GND))
BUS_BORE_D = 3.4                    # M3 bolts pass through the lid bus bosses
BUS_CB_D, BUS_CB_DEPTH = 6.2, 4.2      # cap head 3.0 tall sits 1.2 recessed
BUS_WEB = 3.0                          # solid ABS above the counterbore
BUS_BOSS_D = 12.0
BUS_BOSS_FACE = Y_LID - (BUS_CB_DEPTH + BUS_WEB)   # 377.0
BUS_HEAD_SEAT = Y_LID - BUS_CB_DEPTH               # 380.0 (underside of the cap head)
BUS_DIV_T = 2.4
BUS_DIV_Z = (BUS_Z_GND + BUS_Z_12V) / 2.0          # 103.5
BUS_DIV_H = 10.5                                   # inward protrusion from the lid inner face
BUS_DIV_TIP = RIM - BUS_DIV_H                      # 370.9
BUS_DIV_X = (IX0 + 2.3 + 0.5, P_A[0] - 0.5)         # 65.6 .. 116.9, 0.5 clear of the lip inner edge / partition A
TERM_T, NUT_T = 0.88, 2.25

def bus_tip(bolt_len):
    """tip Y of an M3 bolt of length bolt_len (under-head length) seated in the counterbore"""
    return BUS_HEAD_SEAT - bolt_len

def add_busbar(m):
    for (_, z) in BUS_POSTS:
        m += cyl_y(BUS_BOSS_D, BUS_BOSS_FACE, RIM + 0.01, BUS_X, z, 64)
    # central horizontal insulating divider, full height from the lid inner face
    m += box(BUS_DIV_X[0], BUS_DIV_X[1], BUS_DIV_TIP, RIM + 0.01, BUS_DIV_Z - BUS_DIV_T / 2, BUS_DIV_Z + BUS_DIV_T / 2)
    for (_, z) in BUS_POSTS:
        m -= cyl_y(BUS_BORE_D, BUS_BOSS_FACE - 1.0, Y_LID + 1.0, BUS_X, z, 32)
        m -= cyl_y(BUS_CB_D, BUS_HEAD_SEAT, Y_LID + 1.0, BUS_X, z, 48)
    return m

# Rev 3.8z9 clearance envelopes, kept separate from the purchased component models.
def uno_clearance_envelopes():
    return {
        "uno_stack_envelope": (box(UB[0], UB[1], BD_Y0, BD_Y0 + UNO_STACK_H, UB_Z[0], UB_Z[1]), "#4dabf7",
                               "Uno + CNC Shield V3 + A4988 measured stack envelope, 36.0 mm from Uno PCB bottom"),
        "uno_wire_bend": (box(UB[0], UB[1], BD_Y0 + UNO_STACK_H, BD_Y0 + UNO_STACK_H + UNO_WIRE_H, UB_Z[0], UB_Z[1]), "#f8f0a0",
                          "Uno top wire-bend zone, 5.0 mm above the 36.0 mm stack"),
    }

def stats(m, name):
    tm = to_tm(m)
    tm.merge_vertices()
    b = tm.bounds
    return dict(name=name, watertight=bool(tm.is_watertight), bodies=int(tm.body_count), volume_cm3=round(tm.volume / 1000.0, 2),
                size=[round(float(b[1][i] - b[0][i]), 2) for i in range(3)], bounds=[[round(float(v), 2) for v in b[0]], [round(float(v), 2) for v in b[1]]])

def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()

# ---------------- : modeled busbar hardware (M3x10 socket-cap bolts, 4 x 0.88 ring lugs, M3 nut per post) ----------------
def _hex_y(af, y0, y1, x, z):
    R = af / math.sqrt(3.0)
    pts = [(x + R * math.cos(math.radians(30 + 60 * i)), z + R * math.sin(math.radians(30 + 60 * i))) for i in range(6)]
    return prism_xz(pts, y0, y1)

def ring_lug(x, z, y_top, angle_deg, od=6.6, barrel_len=6.5, barrel_w=4.0):
    """one 0.88 mm ring lug whose top face is at y_top; barrel leaves the ring along angle_deg (0 = +X, 90 = +Z)"""
    y0 = y_top - TERM_T
    ring = cyl_y(od, y0, y_top, x, z, 40) - cyl_y(3.2, y0 - 0.1, y_top + 0.1, x, z, 24)
    a = math.radians(angle_deg)
    ux, uz = math.cos(a), math.sin(a)
    px, pz = -uz, ux
    r0 = od / 2 - 1.2
    pts = []
    for (du, dp) in ((r0, -barrel_w / 2), (r0 + barrel_len, -barrel_w / 2), (r0 + barrel_len, barrel_w / 2), (r0, barrel_w / 2)):
        pts.append((x + ux * du + px * dp, z + uz * du + pz * dp))
    return ring + prism_xz(pts, y0, y_top)

LUG_ANGLES = {"+12V": (20.0, 160.0, 55.0, 125.0), "GND": (340.0, 200.0, 305.0, 235.0)}   # barrels fanned away from the divider

def busbar_hardware(bolt_len=10.0, n_terms=4):
    """dict name -> (Manifold, colour, label); hardware of the internal lid busbar, world frame"""
    out = {}
    face = BUS_BOSS_FACE
    for (nm, z) in BUS_POSTS:
        tag = "12v" if nm == "+12V" else "gnd"
        head = cyl_y(5.5, BUS_HEAD_SEAT, BUS_HEAD_SEAT + 3.0, BUS_X, z, 40)
        shank = cyl_y(3.0, bus_tip(bolt_len), BUS_HEAD_SEAT, BUS_X, z, 28)
        out["bus_bolt_" + tag] = (head + shank, "#868e96", "M3x%d socket-cap bolt, %s busbar stud (head recessed in the lid outer face)" % (int(bolt_len), nm))
        terms = None
        for k in range(n_terms):
            t = ring_lug(BUS_X, z, face - k * TERM_T, LUG_ANGLES[nm][k % 4])
            terms = t if terms is None else terms + t
        out["bus_rings_" + tag] = (terms, "#d9480f" if nm == "+12V" else "#343a40", "%d x 0.88 mm ring terminals on the %s stud" % (n_terms, nm))
        ny1 = face - n_terms * TERM_T
        nut = _hex_y(5.5, ny1 - NUT_T, ny1, BUS_X, z) - cyl_y(3.05, ny1 - NUT_T - 0.1, ny1 + 0.1, BUS_X, z, 20)
        out["bus_nut_" + tag] = (nut, "#adb5bd", "M3 nut (2.25 thick) on the %s stud" % nm)
    return out

# ---------------- : lid-clamped strain relief pinch tabs + internal zip-tie anchor posts ----------------
# Lid prints outer face on the bed (-Y up in print): tabs grow straight up from the lid inner face (Y 381.4).
# Base prints back plate on the bed (+Y up): posts grow straight up from the back plate inner face (Y 343.2).
TAB_SIDE_CLR = 0.3        # tab side clearance inside the base notch
TAB_TIP_R = 0.8           # rounded tip radius
POST_TOP = 367.0
POST_SLOT_W = 3.0         # zip-tie slot width (2.5 mm tie)
POST_SLOT_H = 1.8         # zip-tie slot height
POST_SLOT_YC = 363.5      # slot centre Y (slot Y 362.6..364.4, 2.6 mm roof to post top)

def _rrect_uy(u0, u1, y_tip, r, y_base):
    """(u, Y) profile: flat tip at y_tip with corner radius r, square root at y_base (+Y)"""
    pts = [(u0, y_base), (u0, y_tip + r)]
    for t in np.linspace(np.pi, 1.5 * np.pi, 9)[1:]:
        pts.append((u0 + r + r * np.cos(t), y_tip + r + r * np.sin(t)))
    pts.append((u1 - r, y_tip))
    for t in np.linspace(1.5 * np.pi, 2.0 * np.pi, 9)[1:]:
        pts.append((u1 - r + r * np.cos(t), y_tip + r + r * np.sin(t)))
    pts += [(u1, y_base)]
    return CrossSection([pts])

def _extrude_uy(cs, v0, v1, wall):
    """extrude a (u, Y) cross-section along the third axis v; wall 'top'/'bot' -> u = X, v = Z; 'right' -> u = Z, v = X"""
    m = Manifold.extrude(cs, v1 - v0)          # (x, y, z) = (u, Y, v)
    if wall in ("top", "bot"):
        m = m.transform([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, v0]])
    else:
        # (u, Y, v) -> (X = v, Y = Y, Z = u)
        m = m.transform([[0, 0, 1, v0], [0, 1, 0, 0], [1, 0, 0, 0]])
    return m

# pinch tabs: (port, u0, u1, tip Y)
# Rev 3.8z9: pinch tips follow the rim, preserving the previous cable pinch gaps.
PINCH_TABS = [
    ("xstep", 70.0 - 11.0 / 2 + TAB_SIDE_CLR, PICO_CX - PICO_W / 2 - TAB_SIDE_CLR, RIM - 5.6),   # 3.4 gap above floor 372.4; Rev 3.8z2: ends at 74.2, only over stepper-cable part; no tab over USB
    ("ystep", PORTS["ystep"]["c"] - PORTS["ystep"]["w"] / 2 + TAB_SIDE_CLR, PORTS["ystep"]["c"] + PORTS["ystep"]["w"] / 2 - TAB_SIDE_CLR, RIM - 5.6),    # 3.4 gap above floor 372.4
    ("xhar", 150.0 - 11.5 / 2 + TAB_SIDE_CLR, 150.0 + 11.5 / 2 - TAB_SIDE_CLR, RIM - 6.2), # 2.8 gap above floor 372.4
    ("pwr", 108.0, 117.0, RIM - 9.2),                                                     # Rev 3.8z: left bay 2.8 gap above floor 369.4 (was 2.0)
    ("pwr", 120.2, 129.2, RIM - 9.3),                                                     # right bay: 2.7 gap above floor 369.4
]

def pinch_tabs():
    out = []
    for (k, u0, u1, tip) in PINCH_TABS:
        wall = PORTS[k]["wall"]
        cs = _rrect_uy(u0, u1, tip, TAB_TIP_R, RIM + 0.01)
        if wall == "top":
            v0, v1 = IZ1 - 0.6, Z1 - 0.4
        elif wall == "bot":
            v0, v1 = Z0 + 0.4, IZ0 + 0.6
        else:
            v0, v1 = IX1 - 0.6, X1 - 0.4
        out.append((k, _extrude_uy(cs, v0, v1, wall)))
    return out

# Rev 3.8z3: all eight zip-tie posts and their slots removed; lid pinch tabs provide strain relief.
REMOVED_TIE_POSTS = [
    ("xstep_L", 64.7, 68.2, 137.8, 143.4, "x"),       # Rev 3.8z2: pair moved 2.3 toward -X to clear the USB plug
    ("xstep_R", 70.5, 74.0, 137.9, 143.5, "x"),
    ("xhar_L", 138.5, 142.5, 137.8, 143.4, "x"),
    ("xhar_R", 157.5, 161.5, 137.8, 143.4, "x"),
    ("ystep_A", 232.7, 237.2, 77.0, 81.0, "z"),    # slot offset toward the right wall, which backs its outer side
    ("ystep_B", 232.7, 237.2, 91.0, 95.0, "z"),
    ("pwr_L", 108.4, 114.0, 64.8, 67.2, "z"),
    ("pwr_R", 123.2, 128.8, 64.8, 67.2, "z"),
]
TIE_POSTS = []
TIE_SLOT_Y = 362.8

def tie_slot_centre(nm, x0, x1, z0, z1, ax):
    if ax == "x":
        return (z0 + z1) / 2
    if nm.startswith("ystep"):
        return IX1 - 0.3 - POST_SLOT_W / 2       # 235.4: slot X 233.9..236.9
    return (x0 + x1) / 2

def tie_slot_cutter(nm, x0, x1, z0, z1, ax):
    hw = POST_SLOT_W / 2
    hs = POST_SLOT_H / 2
    c = tie_slot_centre(nm, x0, x1, z0, z1, ax)
    y = TIE_SLOT_Y
    pts = [(c - hw, y - hs), (c + hw, y - hs), (c + hw, y + hs),
           (c, y + hs + hw), (c - hw, y + hs), (c, y - hs - hw)]
    # order around the hexagon
    pts = [(c, y - hs - hw), (c + hw, y - hs), (c + hw, y + hs),
           (c, y + hs + hw), (c - hw, y + hs), (c - hw, y - hs)]
    if ax == "x":
        # (transverse, Y, extrusion) -> (X, Y, Z)
        m = Manifold.extrude(CrossSection([pts]), x1 - x0 + 2.0)
        return m.transform([[0, 0, 1, x0 - 1], [0, 1, 0, 0], [1, 0, 0, 0]])
    m = Manifold.extrude(CrossSection([pts]), z1 - z0 + 2.0)
    return m.translate([0, 0, z0 - 1])

def tie_posts():
    out = []
    for t in TIE_POSTS:
        nm, x0, x1, z0, z1, ax = t
        p = box(x0, x1, Y_IN - 0.01, POST_TOP, z0, z1)
        p -= tie_slot_cutter(*t)
        out.append((nm, p))
    return out

_build_base_plain = build_base
_build_lid_plain = build_lid

def build_base():
    m = _build_base_plain()
    for (_, p) in tie_posts():
        m += p
    return m

# ----------------  inside: PWM controller inside the Logic bay, pot shaft up through the top wall ----------------
# the designer: PWM 16 mm thick; pot bushing dia 6.8, only 5 mm of thread; nut + washer 2.4 mm; washer dia 11.4.
# Board flat and parallel to the Logic board, component side toward the lid (+Y) so the terminal screws are reachable with the lid off.
# Potentiometer (side-entry, shaft in the board plane) points +Z through the top wall of the base.
# Rev 3.8q fix: the whole board stays inside the Logic bay (X 62.8..117.4) and partition A is not cut.
#   the designer's photo: pot near one edge of the ~28 mm wide board, about 8 mm from that edge; with the pot pointing +Z and
#   components facing the lid (+Y) that edge is the +X edge. Board X 86.5..114.5, pot axis X 106.5 (8.0 from the +X edge).
#   The Logic-bay top lid screw and its dia 6 boss moved from X 90 to X 81 (boss X 78.0..84.0), 2.5 mm from the board edge 86.5.
# Pot axis Y 372.6: 16 mm envelope Y 364.6..380.6 (0.8 to lid inner face 381.4). Washer recess dia 12.4 reaches Y 378.8,
#   leaving a 2.6 mm rim to the base rim Y 381.4.
# Rev 3.8z3: the designer's measurements, knob axis fixed. Board 27.0 across X, about 12.0 through Y.
# Normal orientation A: X 88.5..115.5; rotated 180 degrees about the knob axis, B: X 97.5..124.5.
# PWM_X0/X1 and PWM_Y0/Y1 now describe the pocket including 0.5 clearance on every side.
PWM_X = 106.5
PWM_Y = BD_Y0 + 23.4
PWM_LONG = 18.0
PWM_SHORT = 9.0
PWM_FRONT = 7.0                     # assumed component side
PWM_BACK = 5.0                      # assumed solder-side PCB face
PWM_SOLDER = 2.5                    # assumed bottom-side solder/lead protrusion
PWM_CLEAR = 0.5
PWM_DIVIDER_CLEAR = 2.0
PWM_PCB_W = PWM_LONG + PWM_SHORT
PWM_X0 = PWM_X - PWM_LONG - PWM_CLEAR       # 88.0 pocket -X edge
PWM_X1 = PWM_X + PWM_LONG + PWM_CLEAR       # 125.0 pocket +X edge
PWM_T = 2 * (PWM_FRONT + PWM_CLEAR)
PWM_Y0 = PWM_Y - max(PWM_FRONT, PWM_BACK + PWM_SOLDER) - PWM_CLEAR   # 364.6, includes extra solder allowance
PWM_Y1 = PWM_Y + max(PWM_FRONT, PWM_BACK + PWM_SOLDER) + PWM_CLEAR   # 380.6
PWM_PCB_L = 30.0                    # along the pot axis, Z (estimate)
PWM_OVERALL = 44.56                 # measured, pot edge to yellow component outer edge
PWM_TOP_Z = IZ1 - 0.4               # 144.8 PCB top edge (pot shoulder side), 0.4 below the top wall inner face
PWM_HOLE_D = 7.2
PWM_REC_D = 12.4
PWM_WALL_LEFT = 2.0                 # wall left under the washer recess
PWM_REC_FLOOR = Z1 - (WALL - PWM_WALL_LEFT)   # 147.2, recess 0.8 deep
PWM_BUSH_D = 6.8
PWM_THREAD_L = 5.0
PWM_NUTW_T = 2.4
PWM_PCB_Z0 = PWM_TOP_Z - PWM_PCB_L  # 114.8
PWM_BOT_Z = PWM_TOP_Z - PWM_OVERALL # 100.24 yellow component bottom
# Rev 3.8z3: side retaining tabs on the lid. Left tab stays below the Pico USB plug;
# right tab stays above the power capacitor (top edge Z 132.0).
PWM_TAB_Z = (116.0, 130.0)
PWM_TAB_Z_R = (134.0, 143.5)
PWM_TAB_CLR = 0.0                   # pocket edges already include 0.5 mm clearance
PWM_TAB_T = 2.0
PWM_TAB_Y0 = PWM_Y - 7.5
PWM_DIV_END = 85.3                  # existing lid insulating divider does not conflict; leave unchanged
PWM_PART_TOP = PWM_Y - max(PWM_FRONT, PWM_BACK + PWM_SOLDER) - PWM_DIVIDER_CLEAR   # 363.1
PWM_PART_Z0 = PWM_BOT_Z - PWM_CLEAR   # 99.74, includes the yellow component in either orientation

def pwm_divider_cut(m):
    """Lower Partition A only under the PWM footprint; remove adjoining corner fillets as well."""
    return m - box(P_A[0] - INNER_FILLET - 0.5, P_A[1] + INNER_FILLET + 0.5,
                   PWM_PART_TOP, RIM + 1.0, PWM_PART_Z0, IZ1)

def pwm_base_features(m):
    """base: dia 7.2 pot hole through the top wall, dia 12.4 washer recess on the outside leaving 2.0 mm wall.
    Partition A is left intact (Rev 3.8q)."""
    m -= cyl_z(PWM_HOLE_D, IZ1 - 1.0, Z1 + 1.0, PWM_X, PWM_Y, 48)
    m -= cyl_z(PWM_REC_D, PWM_REC_FLOOR, Z1 + 1.0, PWM_X, PWM_Y, 64)
    return m

def pwm_lid_features(m):
    """lid: preserve the insulating divider, relieve the lip across both orientations, and add retaining tabs.
 Rev 3.8z9: the PWM controller stays fixed, so these two tabs reach back to its unchanged position."""
    m -= box(PWM_DIV_END, P_A[0], BUS_DIV_TIP - 0.1, RIM + 0.02, BUS_DIV_Z - BUS_DIV_T / 2 - 0.1, BUS_DIV_Z + BUS_DIV_T / 2 + 0.1)
    m -= box(PWM_X0 - 2.0, PWM_X1 + 0.5, RIM - 2.1, RIM + 0.02, IZ1 - 2.6, IZ1 + 0.1)
    z0, z1 = PWM_TAB_Z
    m += box(PWM_X0 - PWM_TAB_T, PWM_X0, PWM_TAB_Y0, RIM + 0.01, z0, z1)
    z0, z1 = PWM_TAB_Z_R
    m += box(PWM_X1, PWM_X1 + PWM_TAB_T, PWM_TAB_Y0, RIM + 0.01, z0, z1)
    return m

def pwm_hardware(flipped=False):
    """PWM controller, world frame. Orientation B is orientation A rotated 180 degrees about the knob axis (Z)."""
    out = {}
    x0, x1 = PWM_X - PWM_LONG, PWM_X + PWM_SHORT
    pcb_y0 = PWM_Y - PWM_BACK
    pcb_y1 = pcb_y0 + 1.6
    out["pwm_pcb"] = (box(x0, x1, pcb_y0, pcb_y1, PWM_PCB_Z0, PWM_TOP_Z), "#c92a2a",
                      "PWM speed controller PCB, 27.0 mm wide from the designer's measurements; length and PCB position estimated")
    out["pwm_solder"] = (box(x0 + 0.5, x1 - 0.5, pcb_y0 - PWM_SOLDER, pcb_y0, PWM_PCB_Z0 + 0.5, PWM_TOP_Z - 0.5),
                         "#a8adb2", "PWM underside solder and lead allowance, 2.5 mm")
    comps = box(PWM_X - 5.0, PWM_X + 5.0, pcb_y1, PWM_Y + 3.4, PWM_TOP_Z - 13.0, PWM_TOP_Z)
    comp_top = PWM_Y + PWM_FRONT
    comps += box(x0 + 1.0, x0 + 12.0, pcb_y1, comp_top, PWM_PCB_Z0 + 3.0, PWM_PCB_Z0 + 12.0)
    comps += box(x0 + 14.0, x1 - 1.0, pcb_y1, comp_top, PWM_PCB_Z0 + 3.0, PWM_PCB_Z0 + 12.0)
    out["pwm_parts"] = (comps, "#2b8a3e", "PWM controller components and two screw terminal blocks, estimated sizes")
    yel = box(x0 + 2.0, x0 + 14.5, pcb_y1, pcb_y1 + 6.0, PWM_BOT_Z, PWM_PCB_Z0 + 1.0)
    out["pwm_yellow"] = (yel, "#e5c04d", "Yellow component on the PCB edge opposite the potentiometer")
    shoulder = IZ1 - 0.4
    bush = cyl_z(PWM_BUSH_D, PWM_TOP_Z - 0.5, shoulder + PWM_THREAD_L, PWM_X, PWM_Y, 32)
    shaft = cyl_z(6.0, PWM_TOP_Z - 0.5, shoulder + PWM_THREAD_L + 9.0, PWM_X, PWM_Y, 32)
    out["pwm_shaft"] = (bush + shaft, "#ced4da", "Potentiometer threaded bushing and shaft")
    wy0 = PWM_REC_FLOOR
    wash = cyl_z(11.4, wy0, wy0 + 0.8, PWM_X, PWM_Y, 48) - cyl_z(7.0, wy0 - 0.1, wy0 + 0.9, PWM_X, PWM_Y, 32)
    nut = tube_z(11.0, 7.0, wy0 + 0.8, wy0 + PWM_NUTW_T, PWM_X, PWM_Y, 6) if hasattr(__import__('r3_lib'), 'tube_z') else (cyl_z(11.0, wy0 + 0.8, wy0 + PWM_NUTW_T, PWM_X, PWM_Y, 6) - cyl_z(7.0, wy0 + 0.7, wy0 + PWM_NUTW_T + 0.1, PWM_X, PWM_Y, 24))
    out["pwm_nut"] = (nut + wash, "#dedede", "Potentiometer washer and nut")
    if flipped:
        out = {k: (m.translate([-PWM_X, -PWM_Y, 0]).rotate([0, 0, 180]).translate([PWM_X, PWM_Y, 0]), c, d)
               for k, (m, c, d) in out.items()}
    return out

_build_base_pwm_prev = build_base

def build_base():
    return pwm_base_features(_build_base_pwm_prev())

def build_lid():
    m = _build_lid_plain()
    for (_, t) in pinch_tabs():
        m += t
    m = pwm_lid_features(m)
    return m

# ---------------- : wire-routing slots in both bay dividers ----------------
# Slots are open at the lid-side (+Y) edge and run down to the back plate floor (Y 343.2).
# Each entry: (centre Z, minimum clear width). Several wires can also stack from the back plate upward.
# 3.0 mm: 22-26 AWG signal wires; 3.5 mm: 18 AWG and small pairs; 4.0 mm: twisted pairs and larger bundles.
DIVIDER_SLOTS = {
    # A remains solid opposite the 60 V input (Z 72.0..84.16) and spark output (Z 114.0..126.16) terminals
    "A": [(88.0, 3.5), (99.0, 3.0), (110.5, 4.0), (129.5, 3.5), (139.0, 4.0)],
    # B: spread along the divider, offset from the SR5200 diode, board standoffs and the lid boss at Z 141.4
    "B": [(76.0, 3.5), (90.0, 3.0), (100.0, 4.0), (110.0, 3.5), (120.0, 4.0), (129.5, 3.0)],
}
DIVIDER_ROUND = 0.6          # rounded entries on both faces of each divider
DIVIDER_TOP_ROUND = 0.8      # rounded lead-in at the lid-side edge

def divider_slot_cutters(name, a=None, b=None, radius=DIVIDER_ROUND):
    if a is None or b is None:
        a, b = P_A if name == "A" else P_B
    cuts = []
    for c, w in DIVIDER_SLOTS[name]:
        lo, hi = c - w / 2.0, c + w / 2.0
        r = radius
        pts = [(a - 0.5, lo - r), (a, lo - r)]
        # rounded lower-Z edge: face a -> straight -> face b
        for t in np.linspace(0.0, math.pi / 2, 7)[1:]:
            pts.append((a + r - r * math.cos(t), lo - r + r * math.sin(t)))
        for t in np.linspace(0.0, math.pi / 2, 7):
            pts.append((b - r + r * math.sin(t), lo - r + r * math.cos(t)))
        pts.append((b + 0.5, lo - r))
        pts.append((b + 0.5, hi + r))
        pts.append((b, hi + r))
        for t in np.linspace(0.0, math.pi / 2, 7)[1:]:
            pts.append((b - r + r * math.cos(t), hi + r - r * math.sin(t)))
        for t in np.linspace(0.0, math.pi / 2, 7):
            pts.append((a + r - r * math.sin(t), hi + r - r * math.cos(t)))
        pts.append((a - 0.5, hi + r))
        cut = prism_xz(pts, Y_IN, PART_TOP + 1.0)

        # lead-in at the open lid-side edge; upper layers only get wider, so no support is needed
        rt = DIVIDER_TOP_ROUND
        prof = [(PART_TOP - rt, lo - r), (PART_TOP - rt, hi + r)]
        upper = []
        lower = []
        for t in np.linspace(0.0, math.pi / 2, 7)[1:]:
            y = PART_TOP - rt + rt * math.sin(t)
            d = rt - rt * math.cos(t)
            upper.append((y, hi + r + d))
            lower.append((y, lo - r - d))
        prof = ([(PART_TOP - rt, lo - r)] + lower +
                [(PART_TOP + 1.0, lo - r - rt), (PART_TOP + 1.0, hi + r + rt)] +
                list(reversed(upper)) + [(PART_TOP - rt, hi + r)])
        cut += prism_yz(prof, a - 0.5, b + 0.5)
        cuts.append(cut)
    return cuts

_build_base_divider_prev = build_base

def build_base():
    m = _build_base_divider_prev()
    for name, (a, b) in (("A", P_A), ("B", P_B)):
        for cut in divider_slot_cutters(name):
            m -= cut
    return m


# ---------------- Rev 3.8z: corner fillets, outer rounding, lid lip lead-in, PWM teardrop ----------------
# STL remains nominal size. ABS shrink compensation is applied by the slicer.
# M3 thread-forming pilots are printed at dia 2.6 with 0.4 entry chamfers; no drilling after printing.
INNER_FILLET = 2.0
OUTER_CORNER_R = 2.0
LIP_CHAMFER = 0.5

def _corner_xz(x, z, sx, sz, y0, y1, r=INNER_FILLET):
    pts = [(x - sx * .05, z - sz * .05), (x + sx * r, z - sz * .05), (x + sx * r, z)]
    for t in np.linspace(-math.pi / 2, math.pi * -1, 13)[1:]:
        u = r + r * math.cos(t)
        v = r + r * math.sin(t)
        pts.append((x + sx * u, z + sz * v))
    pts.append((x - sx * .05, z + sz * r))
    return prism_xz(pts, y0, y1)

def _back_fillet(axis, wall, sign, a0, a1, r=INNER_FILLET):
    # along Z: wall is X=wall; along X: wall is Z=wall
    pts = [(-.05, Y_IN - .05), (r, Y_IN - .05), (r, Y_IN)]
    for t in np.linspace(0.0, math.pi / 2, 13)[1:]:
        u = r - r * math.sin(t)
        v = r - r * math.cos(t)
        pts.append((u, Y_IN + v))
    pts.append((-.05, Y_IN + r))
    cs = CrossSection([_revz_ccw(pts)])
    m = Manifold.extrude(cs, a1 - a0)
    # extrusion coordinates: u, v=Y, w=along
    if axis == "z":
        return m.transform([[sign, 0, 0, wall], [0, 1, 0, 0], [0, 0, 1, a0]])
    return m.transform([[0, 0, 1, a0], [0, 1, 0, 0], [sign, 0, 0, wall]])

def _revz_ccw(pts):
    area = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts)))
    return pts if area > 0 else list(reversed(pts))

def _outer_rounds(m, y0, y1):
    r = OUTER_CORNER_R
    for x, z, sx, sz in [(X0, Z0, 1, 1), (X1, Z0, -1, 1), (X0, Z1, 1, -1), (X1, Z1, -1, -1)]:
        cx, cz = x + sx * r, z + sz * r
        xa, xb = sorted((x - sx * .1, cx))
        za, zb = sorted((z - sz * .1, cz))
        cut = box(xa, xb, y0 - 1, y1 + 1, za, zb) - cyl_y(2 * r, y0 - 2, y1 + 2, cx, cz, 64)
        m -= cut
    return m

def corner_fillets(thin=None):
    r = INNER_FILLET
    top = RIM - 2.3          # stop below the lid locating lip
    vertical, back = [], []
    if thin is None:
        for x, sx in [(IX0, 1), (IX1, -1)]:
            for z, sz in [(IZ0, 1), (IZ1, -1)]:
                vertical.append(_corner_xz(x, z, sx, sz, Y_IN - .01, top))
            back.append(_back_fillet("z", x, sx, IZ0, IZ1))
    for a, b in ((P_A, P_B) if thin is None else thin):
        for x, sx in [(a, -1), (b, 1)]:
            for z, sz in [(IZ0, 1), (IZ1, -1)]:
                vertical.append(_corner_xz(x, z, sx, sz, Y_IN - .01, PART_TOP))
            back.append(_back_fillet("z", x, sx, IZ0, IZ1))
    if thin is None:
        for z, sz in [(IZ0, 1), (IZ1, -1)]:
            back.append(_back_fillet("x", z, sz, IX0, IX1))

    common = []
    c = .5
    # board standoffs and lid bosses
    lg, pw, un = board_holes()
    for x, z in lg + pw + un:
        common.append(cyl_y(BOARD_BOSS_D + 2 * c, Y_IN - .1, RIM + .1, x, z, 48))
    # Keep existing fillets around the T-junction lid bosses so the bosses merge smoothly.
    # Final base build restores the pilot holes.
    # frame mounting slots and prototype reinforcement pads
    for x in COLC:
        for z in MOUNT_Z:
            common.append(box(x - 8.5, x + 8.5, Y_IN - .1, RIM + .1, z - 5.5, z + 5.5))
    for nm, x0, x1, z0, z1, ax in TIE_POSTS:
        common.append(box(x0 - c, x1 + c, Y_IN - .1, RIM + .1, z0 - c, z1 + c))
    # divider slots: keep their full width and rounded entries clear
    for name, (a, b) in (("A", P_A), ("B", P_B)):
        for zz, ww in DIVIDER_SLOTS[name]:
            common.append(box(a - r - .5, b + r + .5, Y_IN - .1, RIM + .1,
                              zz - ww / 2 - 1.1, zz + ww / 2 + 1.1))
    # cable and USB ports
    for k, p in PORTS.items():
        lo, hi = p["c"] - p["w"] / 2 - c, p["c"] + p["w"] / 2 + c
        if p["wall"] == "top":
            fl = p.get("floor", RIM - p["depth"])
            common.append(box(lo, hi, fl - c, RIM + .1, IZ1 - r - .5, Z1))
        elif p["wall"] == "bot":
            fl = p.get("floor", RIM - 12.0)
            common.append(box(lo, hi, fl - c, RIM + .1, Z0, IZ0 + r + .5))
        elif p["wall"] == "right":
            fl = p.get("floor", RIM - 12.0)
            common.append(box(IX1 - r - .5, X1, fl - c, RIM + .1, lo, hi))
        elif p["wall"] == "left":
            fl = p.get("floor", PICO_FLOOR_Y)
            common.append(box(X0, IX0 + r + .5, fl - c, RIM + .1, lo, hi))
    # PWM controller and its anti-rotation tabs near the lid
    common.append(box(PWM_X0 - 2.9, PWM_X1 + 2.9, PWM_Y0 - c, RIM + .1, PWM_BOT_Z - c, IZ1))

    ex = Manifold.batch_boolean(common, __import__("manifold3d").OpType.Add)
    # vertical fillets must not interfere when boards are lowered in; back-plate fillets stay below all boards
    proj = []
    for x0, x1, z0, z1 in [
        (LB[0], LB[1], LB_Z[0], LB_Z[1]),
        (PB[0], PB[1], LB_Z[0], LB_Z[1]),
        (UB[0] - .3, UB[1] + .3, UB_Z[0], UB_Z[1]),
        (USB_CX - 6.5, USB_CX + 6.5, IZ0, 78.0),
        (182.0, 192.8, 65.0, 79.5),       # Uno barrel jack
        (PICO_CX - 4.1, PICO_CX + 4.1, PICO_MOUTH_Z - 6.0, PICO_MOUTH_Z + 0.4),       # modelled Pico USB
    ]:
        proj.append(box(x0 - c, x1 + c, Y_IN - .1, RIM + .1, z0 - c, z1 + c))
    ep = ex + Manifold.batch_boolean(proj, __import__("manifold3d").OpType.Add)
    v = Manifold.batch_boolean(vertical, __import__("manifold3d").OpType.Add) - ep
    bk = Manifold.batch_boolean(back, __import__("manifold3d").OpType.Add) - ex
    return v, bk

_build_base_rev38y = build_base
_build_lid_rev38y = build_lid

def build_base():
    m = _build_base_rev38y()
    v, bk = corner_fillets()
    added = [q for q in (v + bk).decompose() if q.volume() > .05]
    if added:
        m += Manifold.batch_boolean(added, __import__("manifold3d").OpType.Add)
    m -= tear_z(PWM_HOLE_D, IZ1 - 1.0, Z1 + 1.0, PWM_X, PWM_Y, ax=0.0, ay=1.0, seg=48)
    m = pwm_divider_cut(m)
    for (x, z) in LID_SCREWS:
        m -= m3_pilot(x, z, RIM, LID_PILOT_DEPTH)
    for i, group in enumerate(board_holes()):
        for (x, z) in group:
            m -= m3_pilot(x, z, PERF_Y0 if i < 2 else BD_Y0, BOARD_PILOT_DEPTH)
    return _outer_rounds(m, Y0, RIM)

def lid_lip_chamfer(m, chamfer=LIP_CHAMFER):
    tip = RIM - 2.0
    ch = chamfer
    # cut profile in (distance outward is negative offset), along Y
    for side in range(4):
        if side == 0: a, sg = IX0 + .3, 1
        elif side == 1: a, sg = IX1 - .3, -1
        elif side == 2: a, sg = IZ0 + .3, 1
        elif side == 3: a, sg = IZ1 - .3, -1
        # boundary: offset = ch - (Y - tip)
        pts = [(-.1, tip - .2), (ch + .2, tip - .2), (-.1, tip + ch + .1)]
        ext = Manifold.extrude(CrossSection([_revz_ccw(pts)]), 200.0)
        if side < 2:
            cut = ext.transform([[sg, 0, 0, a], [0, 1, 0, 0], [0, 0, 1, Z0 - 5]])
        else:
            cut = ext.transform([[0, 0, 1, X0 - 5], [0, 1, 0, 0], [sg, 0, 0, a]])
        m -= cut
    return m

def build_lid():
    m = _build_lid_rev38y()
    # limit chamfer to the locating lip: pinch tabs that touch the lip region are kept out by applying only
    # after subtracting, then restoring the original pinch tabs.
    m = lid_lip_chamfer(m)
    for _, t in pinch_tabs():
        m += t ^ box(X0 - 1, X1 + 1, RIM - 20, RIM - .0, Z0 - 1, Z1 + 1)
    return _outer_rounds(m, RIM, Y_LID)

if __name__ == "__main__":
    base = build_base(); lid = build_lid()
    pb_ = OUTD + "r3_17a_unified_enclosure_base_x1.stl"
    pl_ = OUTD + "r3_17b_unified_enclosure_lid_x1.stl"
    to_tm(base).export(pb_); to_tm(lid).export(pl_)
    #  inside: external r3_17c PWM housing removed (archived), no longer exported
    rep = dict(base=stats(base, "r3_17a"), lid=stats(lid, "r3_17b"))
    rep["base"]["md5"] = md5(pb_); rep["lid"]["md5"] = md5(pl_)
    rep["usb_cx"] = USB_CX; rep["uno_holes"] = board_holes()[2]
    print(json.dumps(rep, indent=1))
