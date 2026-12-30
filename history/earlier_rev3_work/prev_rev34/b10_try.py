import sys; sys.path.insert(0,"project files")
from r3_lib import *
XF = 134.0          # mounting-boss plane (gearbox side)
XP0 = XF; XP1 = XF + 5.8   # plate
YB0, YB1 = 231.5, 292.0
ZB0 = 126.0
def build_10_new():
    m = box(XP0, XP1, YB0, YB1, ZB0, ARM_Z0)
    # top flange under r3_08d, 6 mm, X 110..XP1, Y 284..292
    m += box(110.0, XP1, 284.0, 292.0, ARM_Z0 - 6.0, ARM_Z0)
    # gussets on -X side of plate, under flange: 45 deg
    for y in ():
        m += prism_xz([(XP0 - 22.0, ARM_Z0 - 6.0 + 0.01), (XP0 + 0.01, ARM_Z0 - 6.0 + 0.01), (XP0 + 0.01, ARM_Z0 - 28.0)], y, y + 3.0)
    for xx, yy in ((XC - 21.0, H_Y0 - 4.0), (XC - 16.0, H_Y0 - 4.0)):
        m -= cyl_z(M3T, ARM_Z0 - 6.5, ARM_Z0 + 1, xx, yy)
    # shaft / bearing boss clearance
    m -= cyl_x(18.0, XP0 - 1, XP1 + 1, TK_Y, TK_Z)
    # 4 M4 clearance holes: u = +11 (far end) and -29 (motor end), v = +-14
    for u in (11.0, -29.0):
        for v in (-14.0, 14.0):
            m -= cyl_x(4.5, XP0 - 1, XP1 + 1, TK_Y + u, TK_Z + v)
            # nut pocket (cyl approx) on +X face: AF 7.2, depth 3.4
            m -= cyl_x(8.2, XP1 - 3.4, XP1 + 1, TK_Y + u, TK_Z + v)
    return m
