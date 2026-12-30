p="project files"; s=open(p).read()
a=s.index("SPOOL = dict(xs=148.8, y=379.0, z=199.0, r_mid=18.0)")
b=s.index("# Rev 3.3b: Logic and Power boxes are BUILT")
new='''# ---- Rev 3.3d: spool axle yawed about Z so the spool centre plane aims straight at the F1 groove (F0 removed) ----
RISER_X = 148.8                      # riser plate / boss centre X (lane centre between the lowered boxes)
SPOOL_Z = 199.0                      # axle height
AXLE_Y_REAR = 360.0                  # riser rear face (print bed face)
WEDGE_T0, WEDGE_OD = 8.5, 20.0       # printed wedge washer: thickness on the axis, outer diameter (seat plane perpendicular to the axle)
SP_STACK = 1.6 + 2.0                 # washer + felt between wedge seat and spool front flange
def _solve_psi():
    t = WEDGE_T0 + SP_STACK + SP_W / 2.0
    lo, hi = 0.05, 1.0
    def g(p):
        prx = RISER_X + 5.0 * math.tan(p)           # axle crosses the plate mid-plane (Y 355) at X = RISER_X
        return (prx - F1[0]) * math.sin(p) + (AXLE_Y_REAR - F1[1]) * math.cos(p) + t - F_R
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if g(lo) * g(mid) <= 0: hi = mid
        else: lo = mid
    return 0.5 * (lo + hi), t
PSI, SP_T = _solve_psi()
PR_X = RISER_X + 5.0 * math.tan(PSI)          # axle point on the riser rear face
AX = (math.sin(PSI), math.cos(PSI))           # axle direction in XY (unit)
SPOOL = dict(xs=PR_X + SP_T * AX[0], y=AXLE_Y_REAR + SP_T * AX[1], z=SPOOL_Z, r_mid=18.0, psi=PSI, pr=(PR_X, AXLE_Y_REAR), t=SP_T)
F1_TAN = (F1[0] + F_R * AX[0], F1[1] + F_R * AX[1])   # wire tangent point on F1 (clockwise wrap, centre on the right of travel)
SHELF = dict(x0=270.0, x1=298.0, y0=308.0, y1=326.0, z0=158.0, z1=164.0)   # compact single-idler F1 bracket
RISER = dict(x0=144.2, x1=153.4, y0=350.0, y1=360.0, z0=148.0, z1=213.0)
SLAB = dict(x0=144.2, x1=153.4, y0=340.0, y1=360.0, z0=128.0, z1=148.0)
BOSS_R = 14.0
def axle_cyl(d, s0, s1, seg=SEG):
    """cylinder of diameter d along the yawed spool axle from s0 to s1 (mm along the axle from the rear-face axle point)"""
    m = cyl_y(d, s0, s1, 0.0, 0.0, seg).rotate([0, 0, -math.degrees(PSI)])
    return m.translate([PR_X, AXLE_Y_REAR, SPOOL_Z])
def axle_tube(od, idia, s0, s1, seg=48):
    return axle_cyl(od, s0, s1, seg) - axle_cyl(idia, s0 - 1, s1 + 1, seg)
'''
s=s[:a]+new+s[b:]
# drop old F0 / SHELF / RISER / SLAB lines that were between a and b (already removed). Remove stale duplicates:
open(p,"w").write(s)
