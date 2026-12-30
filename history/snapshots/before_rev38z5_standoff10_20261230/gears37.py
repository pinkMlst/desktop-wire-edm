"""Rev 3.7 geared wire take-up: 12T pinion on the 5840-31ZY +X shaft driving a 48T geared take-up spool (4:1), module 1.5, 20 deg involute.
All geometry in engineering frame (X right, Y rear, Z up), axes along X."""
from r3_lib import *
from r3_lib import _ccw
import shapely.geometry as sg
from shapely.ops import unary_union

G_MOD = 1.5
G_PA = 20.0
G_ZP = 12
G_ZG = 48
G_BACKLASH = 0.28            # total circumferential backlash (tooth thinning shared by both gears)
G_CD = G_MOD * (G_ZP + G_ZG) / 2.0          # 45.0
G_ANG = 225.0                # direction from pinion axis to driven axis (deg, from +Y toward +Z)
PIN_Y, PIN_Z = TK_Y, TK_Z
DRV_Y = PIN_Y + G_CD * math.cos(math.radians(G_ANG))
DRV_Z = PIN_Z + G_CD * math.sin(math.radians(G_ANG))

GEAR_X0, GEAR_X1 = 140.6, 145.4            # common gear plane (pinion and driven gear), 4.8 thick, 1.0 off the r3_10 plate face
PIN_COLLAR_X1 = 150.6                       # pinion retention collar to near shaft tip 151.5
BAR_X1 = 153.9                              # spool barrel end (groove 8.5 wide)
LIP_X1 = 156.1                              # +X lip end (2.2 long, 45 deg taper)
BAR_R = 14.0                                # spool core radius (28 mm OD)
LIP_R = 16.2
JRN_D = 6.0                                 # printed journal OD on r3_10
SPOOL_BORE = 6.5
JRN_X1 = 156.5                              # journal end (0.4 past lip, bolt head bears here)
AXLE_BORE = 3.4

def _inv(a):
    return math.tan(a) - a

def gear_polygon(z, mod=G_MOD, pa=G_PA, backlash=G_BACKLASH, phase_deg=0.0, n_inv=9):
    """Involute spur gear outline centred at origin; phase_deg rotates the gear (tooth centre of tooth 0 at phase_deg)."""
    rp = mod * z / 2.0
    a = math.radians(pa)
    rb = rp * math.cos(a)
    ra = rp + mod
    rf = rp - 1.25 * mod
    s_p = math.pi * mod / 2.0 - backlash / 2.0          # tooth thickness at pitch circle
    half_p = s_p / (2.0 * rp)
    inv_a = _inv(a)
    def half_ang(r):
        ar = math.acos(min(1.0, rb / r))
        return half_p + inv_a - _inv(ar)
    r_start = max(rb, rf)
    rs = np.linspace(r_start, ra, n_inv)
    pitch_ang = 2 * math.pi / z
    pts = []
    for k in range(z):
        c = math.radians(phase_deg) + k * pitch_ang
        # root arc from previous tooth to this tooth (lower side)
        # lower flank
        if rf < rb:
            pts.append((rf * math.cos(c - half_ang(rb)), rf * math.sin(c - half_ang(rb))))
        for r in rs:
            h = half_ang(r)
            pts.append((r * math.cos(c - h), r * math.sin(c - h)))
        # tip arc
        h_a = half_ang(ra)
        for t in np.linspace(-h_a, h_a, 4)[1:-1]:
            pts.append((ra * math.cos(c + t), ra * math.sin(c + t)))
        for r in rs[::-1]:
            h = half_ang(r)
            pts.append((r * math.cos(c + h), r * math.sin(c + h)))
        if rf < rb:
            pts.append((rf * math.cos(c + half_ang(rb)), rf * math.sin(c + half_ang(rb))))
        # root arc to next tooth
        h_r = half_ang(r_start)
        a0 = c + h_r; a1 = c + pitch_ang - h_r
        for t in np.linspace(a0, a1, 5)[1:-1]:
            pts.append((rf * math.cos(t), rf * math.sin(t)))
    return pts

def gear_solid_x(z, x0, x1, yc, zc, phase_deg=0.0):
    pts = [(yc + p[0], zc + p[1]) for p in gear_polygon(z, phase_deg=phase_deg)]
    return prism_yz(pts, x0, x1)

# mesh phasing: line of centres from pinion to driven is at G_ANG; pinion tooth centred on it, driven gap centred on it (opposite side)
PIN_PHASE = G_ANG
DRV_PHASE = (G_ANG + 180.0) + 180.0 / G_ZG

def d_bore_x(x0, x1, yc, zc, d=8.25, flat=7.25):
    """8 mm D-shaft bore with print clearance; flat on +Z side"""
    b = cyl_x(d, x0, x1, yc, zc, 64)
    zf = zc + (flat - d / 2.0)
    b -= box(x0 - 0.1, x1 + 0.1, yc - d, yc + d, zf, zc + d)
    return b

def build_pinion():
    """r3_10b: 12T m1.5 pinion + retention collar, D-bore 8.25 / flat 7.25, snug press fit on the D-shaft (no room for a captive nut in the hub). Prints flat (gear -X face on bed)."""
    m = gear_solid_x(G_ZP, GEAR_X0, GEAR_X1, PIN_Y, PIN_Z, PIN_PHASE)
    m += cyl_x(13.0, GEAR_X1 - 0.01, PIN_COLLAR_X1, PIN_Y, PIN_Z, 64)
    m -= d_bore_x(GEAR_X0 - 1, PIN_COLLAR_X1 + 1, PIN_Y, PIN_Z)
    return m

CN_AF_37 = 5.80

def build_geared_spool():
    """r3_10c: 48T m1.5 driven gear (gear face = -X flange) + 28 mm spool barrel + 45 deg tapered +X lip. One piece, prints gear face down."""
    m = gear_solid_x(G_ZG, GEAR_X0, GEAR_X1, DRV_Y, DRV_Z, DRV_PHASE)
    m += cyl_x(2 * BAR_R, GEAR_X1 - 0.01, BAR_X1, DRV_Y, DRV_Z, 96)
    # 45 deg tapered lip
    lip = Manifold.cylinder(LIP_X1 - BAR_X1 + 0.01, BAR_R, LIP_R, 96).rotate([0, 90, 0]).translate([BAR_X1 - 0.01, DRV_Y, DRV_Z])
    m += lip
    m -= cyl_x(SPOOL_BORE, GEAR_X0 - 1, LIP_X1 + 1, DRV_Y, DRV_Z, 64)
    return m

# ---------------- r3_10 axle arm (Rev 3.7) ----------------
ARM_W_Y0 = 222.0          # arm reaches forward to wrap the axle boss
BOSS_R = 8.0             # axle boss outer radius
NUT_X0, NUT_X1 = 135.6, 138.4   # captive M3 nut slot (2.8 wide) inside the plate thickness X 134..139.6

def _arm_profile():
    """YZ outline of the forward/down axle arm: union of plate-edge strip, tangent web to the boss, and boss disc."""
    strip = sg.box(ARM_W_Y0, 117.5, 250.0, 150.0)
    boss = sg.Point(DRV_Y, DRV_Z).buffer(BOSS_R, resolution=48)
    web = sg.Polygon([(222.0, 150.0), (250.0, 150.0), (250.0, 117.5), (DRV_Y + BOSS_R, DRV_Z + 2.0), (DRV_Y - BOSS_R + 1.0, DRV_Z)]).convex_hull
    return unary_union([strip, boss, web])

def axle_features(m):
    prof = _arm_profile()
    arm = prism_yz(list(prof.exterior.coords)[:-1], 134.0, 139.6)
    m = m + arm
    # stationary printed journal (spool bearing surface), teardrop roof toward -Y (print up in yrear)
    # plain round journal: a horizontal cylinder along X prints as stacked circles in yrear (checked ovh == [])
    m += cyl_x(JRN_D, 139.6 - 0.01, JRN_X1, DRV_Y, DRV_Z, 64)
    # M3 axle bolt bore (teardrop toward -Y) through arm + journal
    m -= tear_x(AXLE_BORE, 133.0, JRN_X1 + 1, DRV_Y, DRV_Z, ay=-1.0, az=0.0)
    # captive M3 nut slot, side entry from -Y (print-up side), 5.80 across flats (Z), 2.8 thick (X)
    m -= box(NUT_X0, NUT_X1, DRV_Y - 12.0, DRV_Y + 3.3, DRV_Z - CN_AF_37 / 2, DRV_Z + CN_AF_37 / 2)
    return m


def return_tangent(rc=BAR_R + 0.34):
    """internal tangent from the rear return pulley (Y_PUL_R, Z_PUL_R, wire radius R_WIRE_PUL) to the spool core radius rc.
    returns (departure angle on the pulley in deg, arrival point on the spool) in (Y, Z)."""
    PC = (Y_PUL_R, Z_PUL_R); RP = R_WIRE_PUL
    C2 = (DRV_Y, DRV_Z)
    d = math.hypot(C2[0] - PC[0], C2[1] - PC[1]); base = math.atan2(C2[1] - PC[1], C2[0] - PC[0])
    rr = RP + rc
    for sgn in (+1, -1):
        th = base + sgn * math.acos(rr / d)
        n = (math.cos(th), math.sin(th))
        p1 = (PC[0] + RP * n[0], PC[1] + RP * n[1])
        if p1[0] > PC[0]:
            p2 = (C2[0] - rc * n[0], C2[1] - rc * n[1])
            a = math.degrees(th) % 360.0
            return (a if a > 270.0 else a + 360.0), p2
