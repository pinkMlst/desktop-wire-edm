"""Rev 3.3 NEMA17 mounts. Engineering frame (X right, Y rear, Z up, mm). Both parts are single-body, support-free as printed.
Y mount (r3_03y): L-corner bracket on the outside-front corner of the Y/front 2020 joint. Leg A hugs the outer face of the left Y rail (bar_L, 2 x M3 into its left T-slot),
the foot hugs the front face of the front cross bar (bar_F, 2 x M3 into its front T-slot); the 8 mm motor plate stands on the foot (flange face at Y -12). Printed motor-plate-face down.
X mount (r3_03x): L-saddle under / behind the left end of the overhead X beam: rear leg on the beam rear face (2 x M3, rear T-slot at Z 138), bottom leg under the beam (2 x M3, bottom T-slot at Y 330);
the 8 mm motor plate (flange face at X -12) stands at the beam end. Printed motor-plate-face down. The top face stays free for railX."""
import sys, math
sys.path.insert(0, "project files")
from r3_lib import *

CB = 6.5          # M3 socket-head counterbore
PIL = 23.0        # NEMA17 pilot boss clearance
HOLE = 3.4
XL = 10.0
# ---------------- bolt layout (shared with the scene hardware) ----------------
Y_LEGA_BOLTS = [(32.0, 10.0), (50.0, 10.0)]      # (Y, Z) into bar_L left face T-slot (Z 10)
Y_FOOT_BOLTS = [(8.0, 10.0), (26.0, 10.0)]       # (X, Z) into bar_F front face T-slot (Z 10)
X_REAR_BOLTS = [(10.0, 138.0), (26.0, 138.0)]    # (X, Z) into the beam rear face T-slot (Z 138)
X_BOT_BOLTS = [(10.0, 330.0), (26.0, 330.0)]     # (X, Y) into the beam bottom face T-slot (Y 330)
MOT_SCREW = 15.5                                 # NEMA17 31 mm square pattern

def build_03y():
    zs = SHAFT_Z
    m = box(-12.0, 32.0, -12.0, -4.0, 0.5, 67.0)          # motor plate (flange face Y -12)
    m += box(-12.0, 32.0, -12.0, 0.0, 0.5, 20.0)          # foot on the bar_F front face
    m += box(-12.0, 0.0, -12.0, 56.0, 0.5, 20.0)          # leg A on the bar_L outer face
    m -= cyl_y(PIL, -13.0, -3.0, XL, zs, 64)              # pilot boss + shaft
    for sx in (-1, 1):
        for sz in (-1, 1):
            x, z = XL + sx * MOT_SCREW, zs + sz * MOT_SCREW
            m -= cyl_y(HOLE, -13.0, -3.0, x, z, 24)
            m -= cyl_y(CB, -7.0, -3.0, x, z, 32)          # head recess on the rear face
    for (y, z) in Y_LEGA_BOLTS:
        m -= cyl_x(HOLE, -13.0, 1.0, y, z, 24); m -= cyl_x(CB, -13.0, -8.0, y, z, 32)
    for (x, z) in Y_FOOT_BOLTS:
        m -= cyl_y(HOLE, -13.0, 1.0, x, z, 24); m -= cyl_y(CB, -13.0, -8.0, x, z, 32)
    return m

def build_03x():
    yc, zc = YB, ZB1 + 25.0
    m = box(-12.0, -4.0, 308.0, 352.0, 150.0, 196.0) + box(-12.0, -4.0, 320.0, 352.0, 120.0, 150.0)   # motor plate (flange face X -12)
    m += box(-12.0, 36.0, 340.0, 348.0, 124.0, 148.0)                                                 # rear leg
    m += box(-12.0, 36.0, 320.0, 348.0, 120.0, 128.0)                                                 # bottom leg
    m -= cyl_x(PIL, -13.0, -3.0, yc, zc, 64)
    for sy in (-1, 1):
        for sz in (-1, 1):
            y, z = yc + sy * MOT_SCREW, zc + sz * MOT_SCREW
            m -= cyl_x(HOLE, -13.0, -3.0, y, z, 24)
            m -= cyl_x(CB, -7.0, -3.0, y, z, 32)
    for (x, z) in X_REAR_BOLTS:
        m -= cyl_y(HOLE, 339.0, 349.0, x, z, 24); m -= cyl_y(CB, 345.0, 349.0, x, z, 32)
    for (x, y) in X_BOT_BOLTS:
        m -= cyl_z(HOLE, 119.0, 129.0, x, y, 24); m -= cyl_z(CB, 119.0, 123.0, x, y, 32)
    return m
