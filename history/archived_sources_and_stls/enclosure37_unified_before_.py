"""Rev 3.7 unified 3-board vertical enclosure (standalone; does not touch build_rev3.py / MANIFEST.md).
World frame: X right, Y rear, Z up. Mounted on the REAR (+Y) faces of both rear vertical 2020 columns.
the designer's measured column spacing: ~110 mm clear gap, ~76-77 mm from the frame edges.
  col_L = [75.0, 95.0], col_R = [205.0, 225.0]  -> gap 110.0, edge distance 75.0 (used here)
  col_L = [76.0, 96.0], col_R = [204.0, 224.0]  -> gap 108.0, edge distance 76.0 (covered by the +-3 mm horizontal mount slots)
Boards, all with long sides vertical, side by side along X, components facing +Y (rear, toward the lid):
  Logic perfboard 70 x 50      on the -X (X motor) side
  Power perfboard 70 x 50      in the middle
  Arduino Uno + CNC Shield V3  68.6 x 53.3 on the +X (Y motor) side, USB-B end UP (+Z)
Print: base with the back plate on the bed (+Y up), lid outer face on the bed. All wall openings are notches open to the rim.
"""
import sys, math, hashlib, json
sys.path.insert(0, "project files")
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection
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
SO_H = 6.0                           # standoff height
BD_Y0 = Y_IN + SO_H                  # 349.2 board back face
BD_T = 1.6
COMP_H = 29.2                        # Uno PCB bottom to A4988 heatsink top (tallest stack, from board back)
CLR = 3.0
RIM = BD_Y0 + COMP_H + CLR           # 381.6 open rim
Y_LID = RIM + LID_T                  # 384.4 lid outer face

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
UB_Z = (68.0, 136.58)                                # uno 68.58 tall, USB-B shell reaches ~142.9
USB_CX = UB[0] + (53.34 - 38.1)                       # USB-B centre: board y 38.1 from the y=0 edge, y=0 edge placed at +X
USB_W = 20.0                              # : 20.0 wide so a USB-B plug hood seats straight in
USB_FLOOR_Y = 349.0                       # : notch floor reaches the board back face (PCB front 350.8, USB-B Y 350.8..361.7)
PICO_FLOOR_Y = 349.0
PICO_CZ = 136.8                           # : Pico micro-USB shell Z 134.0..139.6, centre 136.8 (was 128.0)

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
    "usb":    dict(wall="top", c=USB_CX, w=USB_W, depth=Z1 - 138.0, label="USB-B (Uno), plug in from above"),
    "xstep":  dict(wall="top", c=70.0, w=9.0, depth=9.0, label="X stepper 4-core"),
    "xhar":   dict(wall="top", c=150.0, w=12.0, depth=9.0, label="X carriage harness: take-up 12 V pair + nozzle (-) lead"),
    # bottom wall (-Z)
    "hv":     dict(wall="bot", c=147.0, w=10.0, depth=9.0, label="60 V DROK input + resistor lead"),
    "wp":     dict(wall="bot", c=124.0, w=8.0, depth=9.0, label="Workpiece (+) lead"),
    "v12":    dict(wall="bot", c=196.0, w=9.0, depth=9.0, label="12 V adapter input"),
    "pump":   dict(wall="bot", c=214.0, w=8.0, depth=9.0, label="DI water pump 12 V"),
    # side walls
    "ystep":  dict(wall="right", c=124.0, w=9.0, depth=9.0, label="Y stepper 4-core"),
    "pico":   dict(wall="left", c=PICO_CZ, w=14.0, depth=8.0, label="Pico micro-USB (logic)"),
}
JUMP = dict(c=118.6, w=8.0, z=118.0)     # jumper notch in partition A (logic <-> power), open to rim
JUMP_B = dict(c=175.6, w=8.0, z=128.0)   # jumper notch in partition B (power bay <-> uno bay, 12 V)

MOUNT_Z = (76.0, 118.0)                  # 2 bolts per column into the column rear T-slot
MOUNT_SLOT_L = 9.4                      # 3.4 wide x 9.4 long -> +-3.0 mm X adjustment

def board_holes():
    lg = [(LB[0] + 3.0, LB_Z[0] + 3.0), (LB[0] + 47.0, LB_Z[0] + 3.0), (LB[0] + 3.0, LB_Z[0] + 67.0), (LB[0] + 47.0, LB_Z[0] + 67.0)]
    pw = [(PB[0] + 3.0, LB_Z[0] + 3.0), (PB[0] + 47.0, LB_Z[0] + 3.0), (PB[0] + 3.0, LB_Z[0] + 67.0), (PB[0] + 47.0, LB_Z[0] + 67.0)]
    # Uno holes, official: (13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56); local x along 68.58 (USB end x=0 -> top), local y along 53.34
    un = []
    for (hx, hy) in ((13.97, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56)):
        un.append((UB[1] - hy, UB_Z[1] - hx))
    return lg, pw, un

# Lid screws: 4 x M3 into dia 6.0 bosses tucked into the band above the boards (top wall inner face Z 145.2).
# Logic / Power board tops sit at Z 137.5, Uno top at 136.6, USB-B shell spans X 188.2..200.2 up to Z 142.9.
# : +X boss moved 226.0 -> 234.2 so it clears the Uno barrel jack (X 218.94..228.94) by 2.26 mm;
# 183.5 -> 180.6 so the widened 20 mm USB-B notch (X 184.24..204.24) does not cut that boss (1.4 mm left).
LID_SCREWS = [(90.0, 141.4), (147.0, 141.4), (180.6, 141.4), (234.2, 141.4)]
LID_BOSS_D = 6.0

def build_base():
    m = box(X0, X1, Y0, RIM, Z0, Z1)
    m -= box(IX0, IX1, Y_IN, RIM + 1.0, IZ0, IZ1)
    # partitions
    for (a, b) in (P_A, P_B):
        m += box(a, b, Y_IN - 0.01, RIM, IZ0 - 0.01, IZ1 + 0.01)
    # jumper notches in partitions (open to rim)
    m -= box(P_A[0] - 1, P_A[1] + 1, RIM - 12.0, RIM + 1, JUMP["z"] - JUMP["w"] / 2, JUMP["z"] + JUMP["w"] / 2)
    m -= box(P_B[0] - 1, P_B[1] + 1, RIM - 12.0, RIM + 1, JUMP_B["z"] - JUMP_B["w"] / 2, JUMP_B["z"] + JUMP_B["w"] / 2)
    # board standoffs
    lg, pw, un = board_holes()
    for (x, z) in lg + pw + un:
        m += cyl_y(6.0, Y_IN - 0.01, BD_Y0, x, z, 32)
        m -= cyl_y(2.75, BD_Y0 - 5.5, BD_Y0 + 0.1, x, z, 24)
    # column mount slots (horizontal, through back plate)
    for cx in COLC:
        for z in MOUNT_Z:
            m -= slot_y(3.4, 3.4, MOUNT_SLOT_L, Y0 - 1, Y_IN + 1, cx, z, "x")
    # ports
    for k, p in PORTS.items():
        if p["wall"] == "top":
            m -= notch_z(p["c"], p["w"], Z1 - p["depth"], Z1 + 1, RIM - p["depth"] - 0.0 if k != "usb" else USB_FLOOR_Y)
        elif p["wall"] == "bot":
            m -= notch_z(p["c"], p["w"], Z0 - 1, Z0 + p["depth"], RIM - 12.0)
        elif p["wall"] == "right":
            m -= notch_x(p["c"], p["w"], X1 - p["depth"], X1 + 1, RIM - 12.0)
        elif p["wall"] == "left":
            m -= notch_x(p["c"], p["w"], X0 - 1, X0 + p["depth"], PICO_FLOOR_Y)
    # lid screw bosses in the 4 outer corners + 4 on the top/bottom walls at the partitions
    for (x, z) in LID_SCREWS:
        m += cyl_y(LID_BOSS_D, Y_IN - 0.01, RIM, x, z, 32)
    for (x, z) in LID_SCREWS:
        m -= cyl_y(2.6, RIM - 10.0, RIM + 0.1, x, z, 24)
    return m

def build_lid():
    m = box(X0, X1, RIM, Y_LID, Z0, Z1)
    # locating lip inside the cavity, 2.0 mm deep, 1.2 mm clearance to walls
    lip = box(IX0 + 0.3, IX1 - 0.3, RIM - 2.0, RIM + 0.01, IZ0 + 0.3, IZ1 - 0.3)
    lip -= box(IX0 + 2.3, IX1 - 2.3, RIM - 2.1, RIM + 0.1, IZ0 + 2.3, IZ1 - 2.3)
    # lip must not cross partitions: cut partition footprints
    for (a, b) in (P_A, P_B):
        lip -= box(a - 0.3, b + 0.3, RIM - 2.1, RIM + 0.1, IZ0, IZ1)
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
    for i in range(3):
        x = UB[0] + 12.0 + i * 12.0
        m -= box(x - 1.4, x + 1.4, RIM - 3, Y_LID + 1, 92.0, 116.0)
    for (x, z) in LID_SCREWS:
        m -= cyl_y(3.4, RIM - 3, Y_LID + 1, x, z, 24)
    return m

def stats(m, name):
    tm = to_tm(m)
    tm.merge_vertices()
    b = tm.bounds
    return dict(name=name, watertight=bool(tm.is_watertight), bodies=int(tm.body_count), volume_cm3=round(tm.volume / 1000.0, 2),
                size=[round(float(b[1][i] - b[0][i]), 2) for i in range(3)], bounds=[[round(float(v), 2) for v in b[0]], [round(float(v), 2) for v in b[1]]])

def md5(p):
    return hashlib.md5(open(p, "rb").read()).hexdigest()

if __name__ == "__main__":
    base = build_base(); lid = build_lid()
    pb_ = OUTD + "r3_17a_unified_enclosure_base_x1.stl"
    pl_ = OUTD + "r3_17b_unified_enclosure_lid_x1.stl"
    to_tm(base).export(pb_); to_tm(lid).export(pl_)
    rep = dict(base=stats(base, "r3_17a"), lid=stats(lid, "r3_17b"))
    rep["base"]["md5"] = md5(pb_); rep["lid"]["md5"] = md5(pl_)
    rep["usb_cx"] = USB_CX; rep["uno_holes"] = board_holes()[2]
    print(json.dumps(rep, indent=1))
