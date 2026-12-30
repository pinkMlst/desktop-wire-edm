import sys, math
import numpy as np, trimesh
import shapely.geometry as sg
from manifold3d import Manifold, CrossSection, OpType

sys.path.insert(0, "project files")
import r3_lib as L
import build_rev3 as B

# ---- Test Rev 3.6g parameters ----
XC, YW, H_Y0, H_Y1, YB = L.XC, L.YW, L.H_Y0, L.H_Y1, L.YB
ARM_Z0, ARM_Z1 = L.ARM_Z0, L.ARM_Z1
CN_AF, CN_H, CN_BORE = B.CN_AF, B.CN_H, B.CN_BORE
NH_Y_36 = B.NH_Y_36

# 1. r3_08d prototype
YC_NOSE = 192.5   # nose semicircle centre (front tip Y = 180.5, +0.5 mm clear of F3 Y=170..180)
H_NOSE, C_NOSE = 197.4, 205.15
H_REAR, C_REAR = 223.0, 226.5
Z_BOT_REAR = 200.6   # above wire_fan Z_top=200.40 at Y=292
HANGER_ROWS_36G = ((16.0, 206.0), (16.0, 218.0))  # 4 x M3x14 (bottom wire-tunnel row 194 eliminated)

def build_08d_36g():
    c = XC
    # Front half-revolved dome (Y <= YC_NOSE): exact orange cross-section on ALL 3 sides (-X, +X, -Y)!
    # 2D profile (r, z): r in [0, 12], vertical side Z=188..197.4, elliptical arch Z=197.4..205.15
    n_arc = 48
    ths = np.linspace(0.0, np.pi / 2.0, n_arc)  # 0 -> r=12, z=197.4; pi/2 -> r=0, z=205.15
    rev_pts = [(0.0, ARM_Z0), (12.0, ARM_Z0)]
    for th in ths:
        rev_pts.append((12.0 * math.cos(th), H_NOSE + (C_NOSE - H_NOSE) * math.sin(th)))
    # ensure last point is exactly r=0
    rev_pts[-1] = (0.0, C_NOSE)
    dome_full = Manifold.revolve(CrossSection([L._ccw(rev_pts)]), 128).translate([XC, YC_NOSE, 0.0])
    dome_front = dome_full ^ L.box(XC - 15, XC + 15, YC_NOSE - 15, YC_NOSE + 0.02, ARM_Z0 - 1, C_NOSE + 1)

    # Rear body (Y = YC_NOSE .. H_Y0=292): lofted slices with:
    # - plan half-width a(y): 12 (<=205), linear 12->20 (205..213), 20 (213..283.5), 24 (283.5..292)
    # - top h(y) linear 197.4 -> 223.0, c(y) linear 205.15 -> 226.5 (unstepped!)
    # - bottom z_bot(y): 188.0 (<=207.5), linear 188.0 -> 200.6 (207.5..292.0)
    def half_w(y):
        if y <= 205.0: return 12.0
        if y <= 213.0: return 12.0 + (y - 205.0)
        if y < 283.5: return 20.0
        return 24.0
    def z_bot(y):
        if y <= 207.5: return ARM_Z0
        return ARM_Z0 + (Z_BOT_REAR - ARM_Z0) * (y - 207.5) / (H_Y0 - 207.5)
    def params(y):
        t = (y - YC_NOSE) / (H_Y0 - YC_NOSE)
        a = half_w(y)
        h = H_NOSE + (H_REAR - H_NOSE) * t
        c_ = C_NOSE + (C_REAR - C_NOSE) * t
        zb = z_bot(y)
        return a, h, c_, zb
    def section(y, n=64):
        a, h, c_, zb = params(y)
        th = np.linspace(np.pi, 0.0, n)
        xs = a * np.cos(th)
        zs = h + (c_ - h) * np.sin(th)
        pts = [(XC - a, zb), (XC - a, h)]
        for x, z in zip(xs, zs):
            pts.append((XC + float(x), float(z)))
        pts += [(XC + a, h), (XC + a, zb)]
        out = []
        for p in pts:
            if not out or abs(p[0] - out[-1][0]) > 1e-6 or abs(p[1] - out[-1][1]) > 1e-6:
                out.append(p)
        return out
    def slab(poly, y):
        cs = CrossSection([L._ccw(poly)])
        return Manifold.extrude(cs, 0.02).rotate([-90, 0, 0]).scale([1, 1, -1]).translate([0, y, 0])

    # Breakpoint Ys so the step at Y=283.5 (20->24 flange) is sharp and vertical!
    ys_main = sorted(set([YC_NOSE, 205.0, 207.5, 213.0, 283.48] + list(np.arange(YC_NOSE, 283.5, 1.5))))
    slabs_main = [slab(section(float(y)), float(y)) for y in ys_main]
    body_main = Manifold.batch_boolean([Manifold.batch_hull([p, q]) for p, q in zip(slabs_main[:-1], slabs_main[1:])], OpType.Add)

    ys_fl = [283.5, 287.75, 292.0]
    slabs_fl = [slab(section(float(y)), float(y)) for y in ys_fl]
    body_fl = Manifold.batch_boolean([Manifold.batch_hull([p, q]) for p, q in zip(slabs_fl[:-1], slabs_fl[1:])], OpType.Add)

    # Overlap join by 0.05 mm so union is cleanly watertight
    m = dome_front + body_main + body_fl

    # Motor notch on -X side (for upright 5840-31ZY motor cylinder, X 103.15..134.15, Y 251.7..282.7)
    m -= L.box(124.0, 135.8, 250.2, 283.6, 187.0, 229.0)
    # yrear print: 45 deg ramp at front end of notch
    m -= Manifold.extrude(CrossSection([L._ccw([(124.0, 250.3), (135.8, 250.3), (130.0, 244.5), (124.0, 244.5)])]), 42.0).translate([0, 0, 187.0])

    # 4 x M3x14 rear flange captive-nut slots (entering from r3_08 rear Y=300; M3x14 tip at Y=286.0)
    # Rear wall Y 289.6..292.0 (2.4 mm), nut slot Y 286.8..289.6 (2.80 mm), blind bore Y 285.5..292.5 (front wall 2.0 mm in 8.5 mm flange Y 283.5..292)
    for dx, z in HANGER_ROWS_36G:
        for sgn in (-1.0, 1.0):
            xx = XC + sgn * dx
            m -= L.cyl_y(CN_BORE, 285.5, H_Y0 + 0.5, xx, z)
            if sgn < 0:
                m -= L.box(c - 24.2, xx + 3.2, 286.8, 286.8 + CN_H, z - CN_AF / 2, z + CN_AF / 2)
            else:
                m -= L.box(xx - 3.2, c + 24.2, 286.8, 286.8 + CN_H, z - CN_AF / 2, z + CN_AF / 2)

    # 4 x M3x14 nose captive-nut slots (entering from r3_08c bottom Z=180; M3x14 tip at Z=194.0)
    # Floor Z 188.0..190.4 (2.4 mm), nut slot Z 190.4..193.2 (2.80 mm), blind bore top Z 195.0
    for y in NH_Y_36:
        for sgn in (-1.0, 1.0):
            xx = XC + sgn * 7.0
            m -= L.tear_z(CN_BORE, ARM_Z0 - 0.5, 195.0, xx, y, 0.0, -1.0)
            if sgn < 0:
                m -= L.box(c - 12.2, xx + 3.2, y - CN_AF / 2, y + CN_AF / 2, 190.4, 190.4 + CN_H)
            else:
                m -= L.box(xx - 3.2, c + 12.2, y - CN_AF / 2, y + CN_AF / 2, 190.4, 190.4 + CN_H)

    # Still subtract wire_fan(False) just in case (should touch nothing!)
    m -= L.wire_fan(False)
    return m

# 2. r3_08c prototype
LEDGE_Z_36G = L.NOZ_TIP_Z + 5.5   # 100.5 (caliper MK8: 5.5 tip + 3.0 hex + 5.0 M6 thread = 13.50 OAL)
POCKET_AF_36G = 6.18              # tight press-fit for 5.98 mm brass hex
POCKET_D_36G = 3.0                # full 3.0 mm hex height -> boss top Z=103.5, full 5.0 mm M6 thread exposed (103.5..108.5)

def build_08c_36g():
    s0, s1 = YW + 10.0, YW + 20.0
    py0 = YW + 11.5
    # Top plate matching r3_08d nose plan at Z=188 (X=XC+-12, semicircular front R=12 at YC_NOSE=192.5, rear flare to Y=207.5)
    # To keep xface (-X on bed) 100% support-free, stem/fork/boss also start at X=XC-12? Wait: let's test X=XC-12..XC+12 vs X=XC-10..XC+10!
    # Wait: if top plate is X=XC-12..XC+12 with semicircle R=12, check overhangs in xface!
    th = np.linspace(np.pi, 0.0, 64)
    top_pts = [(XC + 12.0 * math.cos(t), YC_NOSE - 12.0 * math.sin(t)) for t in th]
    top_pts += [(XC + 12.0, 205.0), (XC + 14.5, 207.5), (XC - 14.5, 207.5), (XC - 12.0, 205.0)]
    # Wait: at Y=205..207.5, r3_08d flares 12 -> 14.5! Keeping it 12 or flaring to 14.5: let's stop top plate at Y=207.5 with X=+-12 (or flare)
    top_pts_flat = [(XC + 12.0 * math.cos(t), YC_NOSE - 12.0 * math.sin(t)) for t in th] + [(XC + 12.0, 207.5), (XC - 12.0, 207.5)]
    top = Manifold.extrude(CrossSection([L._ccw(top_pts_flat)]), 8.0).translate([0, 0, ARM_Z0 - 8.0])

    # Stem X=XC-12..XC+12 (matches top plate -X bed face X=138!)
    stem = L.box(XC - 12, XC + 12, s0, s1, LEDGE_Z_36G - 2.5, ARM_Z0)
    stem -= L.box(XC - 13, XC + 13, s0 - 1, py0, L.F3_Z - 9.0, ARM_Z0 + 1)

    # Rounded pulley holder fork (-X side: X=XC-12..XC-2.4)
    # Round front nose centered at (F3_Y=175, F3_Z=175) with R=7.0, flat top Z=180, smooth bottom tangent to Z=166
    fork_2d = sg.Point(L.F3_Y, L.F3_Z).buffer(7.0, resolution=32).union(
        sg.box(L.F3_Y, L.F3_Z - 7.0, py0 + 0.5, ARM_Z0)
    ).union(
        sg.Polygon([(L.F3_Y, L.F3_Z - 7.0), (L.F3_Y + 7.0, L.F3_Z - 9.0), (py0 + 0.5, L.F3_Z - 9.0), (py0 + 0.5, L.F3_Z - 7.0)])
    )
    # Clip top at ARM_Z0=188 (actually fork top joins top plate at Z=180, and at Y=168..180.5 it's below Z=182, wait: R=7 around Z=175 reaches Z=182! Clip at Z=180 or let it blend into top plate!)
    fork_2d = fork_2d.intersection(sg.box(160.0, L.F3_Z - 9.0, py0 + 0.5, ARM_Z0))
    fork = L.prism_yz(list(fork_2d.exterior.coords)[:-1], XC - 12.0, XC - 2.4)
    fork -= L.cyl_x(L.M3, XC - 13, XC - 2.0, L.F3_Y, L.F3_Z)

    # Lower press-fit MK8 nozzle boss: Z = 98.0 .. 103.5 (5.5 mm tall)
    # Round nose plan centered at (XC, 172.0), rx=12, ry=8 -> matches X=XC+-12!
    boss_top = LEDGE_Z_36G + POCKET_D_36G  # 103.5
    boss_bot = LEDGE_Z_36G - 2.5           # 98.0
    boss = L.box(XC - 12, XC + 12, YW - 6.0, s1, boss_bot, boss_top)
    boss -= L.cyl_z(6.0, boss_bot - 1, LEDGE_Z_36G + 0.01, XC, YW)  # 6.0 mm bore clears cone, seats 6.90 mm AC hex
    # Orient hexprism_z so flat faces are perpendicular to Y and points are along X (+X print-up -> 60 deg self-supporting roof!)
    R_hex = POCKET_AF_36G / math.sqrt(3.0)
    hex_pts = [(XC + R_hex * math.cos(math.radians(60 * i)), YW + R_hex * math.sin(math.radians(60 * i))) for i in range(6)]
    boss -= Manifold.extrude(CrossSection([hex_pts]), POCKET_D_36G + 1.0).translate([0, 0, LEDGE_Z_36G])

    # Round lower nozzle boss front (keep vertical walls in xface -> wait: check overhang of rx=12 on X=+-12!)
    m = top + stem + fork + boss
    m -= L.box(XC - 2.0, XC + 2.0, YW - 3.0, YW + 39.0, L.Z_RUN - 2.0, L.Z_RUN + 2.0)
    for y in NH_Y_36:
        for xx in (XC - 7.0, XC + 7.0):
            m -= L.tear_z(L.M3, ARM_Z0 - 9, ARM_Z0 + 1, xx, y)
    m -= L.wire_fan(True)
    return m

# 3. r3_10 prototype (lowered 14 mm: TK_Z=136.0, 3 x M3x12 at (133, 182), (167, 182), (167, 144), prints yrear!)
TK_Z_36G = 136.0
DZ_TK = TK_Z_36G - L.TK_Z   # -14.0
TK_BOLTS_36G = ((133.0, 182.0), (167.0, 182.0), (167.0, 144.0))

def build_10_36g():
    TKM_XF, TKM_XP1 = B.TKM_XF, B.TKM_XP1
    TK_FL_Y0 = B.TK_FL_Y0   # 287.0
    # Lowered motor plate: Z 131.5-14 .. 186.5-14 = 117.5 .. 172.5
    r_c = 6.0
    z_p0, z_p1 = 131.5 + DZ_TK, 186.5 + DZ_TK
    plate_2d = sg.box(246.0 + r_c, z_p0 + r_c, 292.0 - r_c, z_p1 - r_c).buffer(r_c, resolution=16)
    rear_strip = sg.box(282.0, z_p0 + 6.0, 292.0, z_p1)
    plate_2d = plate_2d.union(rear_strip)
    m = L.prism_yz(list(plate_2d.exterior.coords)[:-1], TKM_XF, TKM_XP1)
    # Rear flange slab (Y 287..292, 5.0 mm thick, sits flat on Y=292 bed in yrear!):
    # - Left-top ear for 3rd M3 at (133, 182): X 128..139.6, Z 172.5..187.0 (plus blend to motor plate at Z 166..172.5, X 134..139.6)
    # - Center-top web connecting left ear to right flange: X 134..172, Z 158..183.5 (below wire_fan Z>=185.1!)
    # - Right flange for (167, 182) and (167, 144): X 162..172, Z 138..187.0
    m += L.box(128.0, 139.6, TK_FL_Y0, 292.0, 175.0, 187.0)       # left ear (above gearbox Z<=174.0)
    m += L.box(TKM_XF, 139.6, TK_FL_Y0, 292.0, 165.0, 175.1)      # vertical neck joining left ear to motor plate
    m += L.box(TKM_XF, 172.0, TK_FL_Y0, 292.0, 158.0, 183.5)      # rear web (clears r3_09 Z<=156 and wire_fan Z>=185.1)
    m += L.box(162.0, 172.0, TK_FL_Y0, 292.0, 138.0, 187.0)       # right flange
    # Notches for cradle tie bolt heads (X 139.8..146.3, 153.7..160.2, Z 167.6..174.1, Y 288.8..292)
    # In yrear (-Y print-up), chamfer the notch roof at 45 deg from Y=288.8 so it's 100% support-free!
    for xa, xb in ((139.8, 146.3), (153.7, 160.2)):
        m -= L.box(xa, xb, 288.8, 292.2, 167.6, 174.1)
        # 45 deg gable roof along X (from Y 288.8 to 288.8 - 3.25 = 285.55)
        xm = 0.5 * (xa + xb); hw = 0.5 * (xb - xa)
        m -= Manifold.extrude(CrossSection([L._ccw([(xa, 288.81), (xb, 288.81), (xm, 288.81 - hw)])]), 174.1 - 167.6).translate([0, 0, 167.6])
    # 3 x M3 mounting holes (vertical in yrear -> plain cyl_y!)
    for xx, zz in TK_BOLTS_36G:
        m -= L.cyl_y(CN_BORE, TK_FL_Y0 - 1, 293.0, xx, zz)
    # Shaft bore + 4 x M4 holes + counterbores (horizontal in yrear -> teardrop pointing -Y!)
    m -= L.tear_x(18.0, TKM_XF - 1, TKM_XP1 + 1, L.TK_Y, TK_Z_36G, ay=-1.0, az=0.0)
    for dy in (-14.0, 14.0):
        for dz in (-11.0, 29.0):
            m -= L.tear_x(4.3, TKM_XF - 1, TKM_XP1 + 1, L.TK_Y + dy, TK_Z_36G + dz, ay=-1.0, az=0.0)
            m -= L.tear_x(8.4, TKM_XP1 - 2.5, TKM_XP1 + 1, L.TK_Y + dy, TK_Z_36G + dz, ay=-1.0, az=0.0)
    m -= L.wire_fan(True, mx=3.0, mz=3.0)
    return m

for nm, fn, ori in [("p08d", build_08d_36g, "yrear"), ("p08c", build_08c_36g, "xface"), ("p10", build_10_36g, "yrear")]:
    m = fn()
    eng = L.to_tm(m)
    tm, b0 = B._orient(eng, ori)
    ovh = B.check_overhangs(tm)
    bodies = len(tm.split(only_watertight=False))
    print(f"{nm} ({ori}): wt={tm.is_watertight} wind={tm.is_winding_consistent} bodies={bodies} vol={eng.volume/1000:.2f}cm3 ext={np.round(tm.extents,1).tolist()} ovh={ovh}")
