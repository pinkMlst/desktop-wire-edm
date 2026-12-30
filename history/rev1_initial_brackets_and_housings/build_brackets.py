
import math, numpy as np, trimesh
from manifold3d import Manifold, CrossSection

SEG = 96
OUT = "project files"

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1-x0, y1-y0, z1-z0]).translate([x0, y0, z0])

def cyl_z(d, z0, z1, x, y):
    return Manifold.cylinder(z1-z0, d/2, d/2, SEG).translate([x, y, z0])

def cyl_x(d, x0, x1, y, z):
    # axis along X
    return Manifold.cylinder(x1-x0, d/2, d/2, SEG).rotate([0, 90, 0]).translate([x0, y, z])

def cyl_y(d, y0, y1, x, z):
    # axis along Y
    return Manifold.cylinder(y1-y0, d/2, d/2, SEG).rotate([-90, 0, 0]).translate([x, y0, z])

def prism_xz(pts, y0, y1):
    """Polygon in XZ plane (list of (x,z)), extruded along Y from y0 to y1."""
    cs = CrossSection([pts])
    m = Manifold.extrude(cs, y1-y0)  # (x, z_poly, extrusion)
    # map: x->x, extrusion(z)->y, z_poly->z : rotate so that
    m = m.transform([[1,0,0,0],[0,0,1,0],[0,1,0,0]])  # swap y and z -> mirrored, fix below
    return m

def gusset_xz(pts, y0, y1):
    # Build prism properly: extrude polygon (x,z) along its normal, then rotate -90 about X:
    # rotation -90 about X maps (x,y,z) -> (x, z, -y). So extrusion axis z -> -y.
    cs = CrossSection([pts])
    m = Manifold.extrude(cs, y1-y0)
    m = m.rotate([90, 0, 0])  # now spans y in [-(y1-y0), 0]
    return m.translate([0, y1, 0])

def slot_z(length, width, z0, z1, x, y, along="x"):
    """Slot (capsule) hole along given in-plane direction, through z."""
    r = width/2
    L = length - width
    if along == "x":
        m = box(x-L/2, x+L/2, y-r, y+r, z0, z1) + cyl_z(width, z0, z1, x-L/2, y) + cyl_z(width, z0, z1, x+L/2, y)
    else:
        m = box(x-r, x+r, y-L/2, y+L/2, z0, z1) + cyl_z(width, z0, z1, x, y-L/2) + cyl_z(width, z0, z1, x, y+L/2)
    return m

def to_trimesh(m):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    f = np.asarray(mesh.tri_verts)
    return trimesh.Trimesh(vertices=v, faces=f, process=True)

def drop_to_bed(tm):
    b = tm.bounds
    tm.apply_translation([-b[0][0], -b[0][1], -b[0][2]])
    return tm

M3 = 3.4
parts = {}

# ---------------- 03 NEMA17 mount ----------------
def nema17():
    base = box(0, 45, -22, 22, 0, 5)
    face = box(0, 6, -22, 22, 0, 47)
    g1 = gusset_xz([(6, 5), (42, 5), (6, 44)], -22, -18)
    g2 = gusset_xz([(6, 5), (42, 5), (6, 44)], 18, 22)
    m = base + face + g1 + g2
    for x in (12, 32):
        m -= cyl_z(M3, -1, 6, x, 0)
    m -= cyl_x(22.8, -1, 7, 0, 25.0)
    for sy in (-15.5, 15.5):
        for sz in (-15.5, 15.5):
            m -= cyl_x(M3, -1, 7, sy, 25.0 + sz)
    return m

# ---------------- 04 608ZZ end block ----------------
def endblock():
    base = box(0, 34, -18, 18, 0, 5)
    # upright tower X 12..22, Y -17..17, rounded top
    tower = box(12, 22, -17, 17, 0, 25) + cyl_x(34, 12, 22, 0, 25)
    # gussets on back side (X 22..32) and front side (X 2..12), 4 mm thick at sides
    gs = []
    for (y0, y1) in ((-17, -13), (13, 17)):
        gs.append(gusset_xz([(22, 5), (32, 5), (22, 33)], y0, y1))
        gs.append(gusset_xz([(12, 5), (2, 5), (12, 33)], y0, y1))
    m = base + tower
    for g in gs:
        m += g
    for x in (7, 27):
        m -= cyl_z(M3, -1, 6, x, 0)
    # bearing pocket from front face X=12, depth 8 (X 12..20), lip X 20..22 with Ø14 through
    m -= cyl_x(22.2, 11, 20, 0, 25.0)
    m -= cyl_x(14.0, 19.9, 23, 0, 25.0)
    return m

# ---------------- 05 Tr8x2 nut carrier ----------------
def nutcarrier():
    # base 32 (X) x 28 (Y) x 5, vertical flange at X 0..5
    base = box(5, 37, -14, 14, 0, 5)
    # flange: rectangle up to Z=12, rounded top R14 about (Y=0,Z=12)
    # rounded top R14, but clipped flat at Z=0 so the base stays on the bed (round bottom would dip to Z=-2)
    fl = (box(0, 5, -14, 14, 0, 12) + cyl_x(28, 0, 5, 0, 12)) ^ box(-1, 6, -15, 15, 0, 30)
    # side gussets from flange back (X=5) to base, outer edges
    gs = [gusset_xz([(5, 5), (20, 5), (5, 22)], -14, -11),
          gusset_xz([(5, 5), (20, 5), (5, 22)], 11, 14)]
    m = base + fl + gs[0] + gs[1]
    # MGN12H 20x20 pattern, centered on base footprint X 5..37 -> center 21
    for dx in (-10, 10):
        for dy in (-10, 10):
            m -= cyl_z(M3, -1, 6, 21 + dx, dy)
    # nut barrel bore
    m -= cyl_x(10.6, -1, 6, 0, 12.0)
    # 4 holes on Ø16 BC at 45 deg
    for sy in (-5.657, 5.657):
        for sz in (-5.657, 5.657):
            m -= cyl_x(M3, -1, 6, sy, 12.0 + sz)
    return m

# ---------------- 06 Y-to-X riser, printed lying on its back ----------------
# Print coords: X = width, Y = height (installed vertical), Z = depth from flat back.
def riser():
    H = 95.0
    foot = box(-18, 18, 0, 6, 0, 40)            # 36 wide x 40 deep x 6 thick
    top = box(-10, 10, H-6, H, 0, 60)           # 20 wide x 60 long x 6 thick
    # I-beam column Y 6..89: back flange Z0..5 full width 26, web 5 thick centered, front flange Z15..20
    # solid 26 x 20 column: an I-beam lying on its back would leave the front flange as an unsupported ceiling
    col_back = box(-13, 13, 6, H-6, 0, 20)
    col_web = None
    col_front = None
    m = foot + top + col_back
    # gussets between I flanges: triangular ribs in the side pockets, at bottom and top, both sides
    # bottom gussets: from foot top (Y=6) outward... place ribs on each side of web connecting flange faces
    # rib plate in plane normal to X, 4 mm thick, spanning Z 5..15
    for (x0, x1) in ((-13, -9), (9, 13)):
        # bottom rib: triangle (Y,Z): (6,15)?? design: from Y=6 at front to higher Y at back
        pass
    # simpler: add side plates? Keep I-beam, add 4 mm ribs between back and front flange near bottom and top
    ribs = []
    for (x0, x1) in ((-13, -9), (9, 13)):
        ribs.append(box(x0, x1, 6, 26, 5, 15))
        ribs.append(box(x0, x1, H-26, H-6, 5, 15))
    # foot holes: MGN12H 20x20. Foot occupies Z 0..40, center Z=20. holes vertical through 6 mm (along Y)
    for dx in (-10, 10):
        for dz in (-10, 10):
            m -= cyl_y(M3, -1, 7, dx, 20 + dz)
    # top holes: 3x on 20 pitch along length (Z), centered Z=30
    for dz in (-20, 0, 20):
        m -= cyl_y(M3, H-7, H+1, 0, 30 + dz)
    return m

# ---------------- 07 workpiece arm clamp ----------------
def wpclamp():
    base = box(0, 34, 0, 34, 0, 6)
    # arm extends in +X from base edge X=34, 60 long, 24 wide centered Y=17, 8 thick
    arm = box(34, 94, 17-12, 17+12, 0, 8)
    m = base + arm
    for dx in (-10, 10):
        for dy in (-10, 10):
            m -= cyl_z(M3, -1, 7, 17 + dx, 17 + dy)
    for d in (32, 48):
        m -= cyl_z(M3, -1, 9, 34 + d, 17)
    return m

# ---------------- 08 upper MK8 nozzle holder ----------------
def upper_guide():
    # mounting pad X 0..24 (along 2020), arm extends in +Y 35 from pad edge Y=24
    pad = box(0, 28, 0, 24, 0, 8)
    arm = box(14-9, 14+9, 24, 24+35, 0, 8)
    tip = cyl_z(18, 0, 8, 14, 24+35-9)  # rounded tip around nozzle
    m = pad + arm + tip
    for x in (14-10, 14+10):
        m -= cyl_z(M3, -1, 9, x, 12)
    m -= cyl_z(5.9, -1, 9, 14, 24+35-9)
    return m

# ---------------- 09 lower ceramic bearing guide ----------------
def lower_guide():
    # mounting flange X 0..44, Y 0..26, 5 thick; clevis cheeks rise in Z, bearing axis along Y
    pad = box(0, 44, 0, 26, 0, 5)
    gap = 7.6
    ch_t = 4.0
    y_c = 13.0
    x_b = 32.0   # bearing center X
    z_b = 19.0   # bearing center Z (bearing OD 22 -> bottom at 8, 3 mm above pad top)
    cheeks = []
    for s in (-1, 1):
        if s < 0:
            y0, y1 = y_c - gap/2 - ch_t, y_c - gap/2
        else:
            y0, y1 = y_c + gap/2, y_c + gap/2 + ch_t
        cheeks.append(box(x_b-13, x_b+13, y0, y1, 0, z_b) + cyl_y(26, y0, y1, x_b, z_b))
    m = pad + cheeks[0] + cheeks[1]
    # T-nut holes, 20 pitch along X
    for x in (7, 7+20):
        m -= cyl_z(M3, -1, 6, x, y_c)
    # axle holes Ø8.2 for M8 pin through both cheeks
    m -= cyl_y(8.2, -1, 27, x_b, z_b)
    return m

# ---------------- 10 worm motor 2020 mount ----------------
def worm_mount():
    # plate 55 (X) x 45 (Y) x 5
    m = box(0, 55, 0, 45, 0, 5)
    # T-nut holes on left strip, 20 pitch along Y
    for y in (22.5-10, 22.5+10):
        m -= cyl_z(M3, -1, 6, 6.5, y)
    # motor pattern 33 x 18 centered at (34, 22.5): slotted holes 7 long
    cx, cy = 32.0, 22.5
    for dx in (-16.5, 16.5):
        for dy in (-9, 9):
            m -= slot_z(7.0, M3, -1, 6, cx+dx, cy+dy, along="x")
    m -= cyl_z(10.0, -1, 6, cx, cy)
    return m

parts = {
 "03_nema17_2020_mount_x2.stl": nema17(),
 "04_608zz_end_block_x2.stl": endblock(),
 "05_tr8x2_nut_carrier_x2.stl": nutcarrier(),
 "06_y_to_x_gantry_riser_95mm_x1.stl": riser(),
 "07_workpiece_arm_clamp_x1.stl": wpclamp(),
 "08_upper_mk8_nozzle_holder_x1.stl": upper_guide(),
 "09_lower_ceramic_bearing_guide_x1.stl": lower_guide(),
 "10_worm_motor_2020_mount_x1.stl": worm_mount(),
}
for name, m in parts.items():
    tm = drop_to_bed(to_trimesh(m))
    tm.export(OUT + name)
    print(name, "bodies", len(m.decompose()), "wt", tm.is_watertight, "wc", tm.is_winding_consistent,
          "ext", np.round(tm.extents, 2), "vol_cm3", round(tm.volume/1000, 3), "status", m.status())
