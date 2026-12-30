"""Build all 12 Rev 2 ABS-printable, support-free STLs for the designer's Desktop Wire EDM.
Every part is built in its natural engineering/assembly local frame first, then rotated
into its support-free print orientation (sitting flat at Z=0) before export.
"""
import os, math, json
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection

OUT = "project files"
os.makedirs(OUT, exist_ok=True)
SEG = 96
M3 = 3.4       # M3 clearance hole
M3_TAP = 2.6   # M3 self-tap pilot
M8 = 8.2       # M8 steel bolt clearance hole
MK8_TAP = 5.5  # M6 tap pilot for brass MK8 nozzle

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def cyl_z(d, z0, z1, x, y, seg=SEG):
    return Manifold.cylinder(z1 - z0, d / 2, d / 2, seg).translate([x, y, z0])

def cyl_x(d, x0, x1, y, z, seg=SEG):
    return Manifold.cylinder(x1 - x0, d / 2, d / 2, seg).rotate([0, 90, 0]).translate([x0, y, z])

def cyl_y(d, y0, y1, x, z, seg=SEG):
    return Manifold.cylinder(y1 - y0, d / 2, d / 2, seg).rotate([-90, 0, 0]).translate([x, y0, z])

def prism_xz(pts, y0, y1):
    """Extrude 2D polygon [(x,z), ...] along Y from y0 to y1."""
    cs = CrossSection([pts])
    m = Manifold.extrude(cs, y1 - y0)  # (x, z, ext)
    m = m.rotate([90, 0, 0])           # (x, -ext, z)
    return m.translate([0, y1, 0])

def prism_yz(pts, x0, x1):
    """Extrude 2D polygon [(y,z), ...] along X from x0 to x1."""
    cs = CrossSection([pts])
    m = Manifold.extrude(cs, x1 - x0)  # (y, z, ext)
    # rotate so (y, z, ext) -> (ext, y, z):
    # Ry(90): (a,b,c)->(c,b,-a); better use explicit 3x4 affine matrix!
    # x' = ext (old z), y' = old x (y), z' = old y (z) -> det = +1!
    m = m.transform([[0, 0, 1, x0],
                     [1, 0, 0, 0],
                     [0, 1, 0, 0]])
    return m

def slot_z(length, width, z0, z1, x, y, along="x"):
    r = width / 2
    L = length - width
    if along == "x":
        return box(x - L/2, x + L/2, y - r, y + r, z0, z1) + cyl_z(width, z0, z1, x - L/2, y) + cyl_z(width, z0, z1, x + L/2, y)
    else:
        return box(x - r, x + r, y - L/2, y + L/2, z0, z1) + cyl_z(width, z0, z1, x, y - L/2) + cyl_z(width, z0, z1, x, y + L/2)

def to_trimesh(m):
    mesh = m.to_mesh()
    v = np.asarray(mesh.vert_properties)[:, :3]
    f = np.asarray(mesh.tri_verts)
    return trimesh.Trimesh(vertices=v, faces=f, process=True)

def drop_to_bed(tm):
    b = tm.bounds
    tm.apply_translation([-b[0][0], -b[0][1], -b[0][2]])
    return tm

def check_overhangs(tm):
    """Return list of downward-facing steep (>45 deg) connected components above Z=0.1 mm."""
    nz = tm.face_normals[:, 2]
    zc = tm.triangles_center[:, 2]
    steep = (nz < -0.715) & (zc > 0.15)
    bad = []
    if steep.any():
        idx = np.where(steep)[0]
        sub = tm.submesh([idx], append=True, only_watertight=False)
        for comp in sub.split(only_watertight=False):
            e = comp.bounds[1] - comp.bounds[0]
            # ignore tiny circular horizontal hole ceilings (<= 8.5 mm span)
            if comp.area > 4.0 and min(e[0], e[1]) > 8.0:
                bad.append((round(float(comp.area), 1), [round(float(v), 1) for v in e], round(float(comp.bounds[0][2]), 1)))
    return bad

# ==============================================================================
# 03: NEMA 17 Side-Mounted End Block (qty 2, leaves 2020 top face 100% clear)
# ==============================================================================
# Built in bar-local frame (u along bar 0..300, v across -10..10, w up 0..20, shaft at v=0, w=45).
# Mounts on v = +10 side face (u=0..40, w=0..20). Faceplate at u=-12..-5.
# Print orientation: u=-12 flat on bed -> (x_p, y_p, z_p) = (v, w, u + 12)
def build_03():
    # Motor faceplate u=-12..-5, v=-22..22, w=23..67
    face = box(-12, -5, -22, 22, 23, 67)
    # Lower connector slab u=-12..-5, v=10..22, w=0..23
    conn = box(-12, -5, 10, 22, 0, 23)
    # Side mounting arm along v=+10..17, u=-5..40, w=0..20 (flush with bar top w=20 -> clears MGN12H car at w=23!)
    arm = box(-5, 40, 10, 17, 0, 20)
    # Outer stiffening gusset on v=16..22 (clears car max v=13.5 by 2.5 mm!)
    # Connects faceplate (u=-5, w=20..62) to arm (u=-5..38, w=20)
    gus = prism_xz([(-5, 20), (38, 20), (-5, 62)], 16, 22)
    # Small lower filler rib under gusset on v=17..22, u=-5..38, w=0..20? No, keep v=10..17 for bolt head clearance!
    # Actually gusset is at w>=20, leaving w=0..20 (M3 bolts at w=10) 100% open on v=17!
    m = face + conn + arm + gus
    # 2x M3 T-nut holes through side arm (along v) at u=10, 30, w=10
    for u in (10.0, 30.0):
        m -= cyl_y(M3, 9, 18, u, 10.0)
    # NEMA 17 pilot bore Ø22.8 and 4x M3 mounting holes at (v=±15.5, w=45±15.5)
    m -= cyl_x(22.8, -13, -4, 0.0, 45.0)
    for sv in (-15.5, 15.5):
        for sw in (-15.5, 15.5):
            m -= cyl_x(M3, -13, -4, sv, 45.0 + sw)
    # Rotate into print orientation: (u, v, w) -> (v, w, u + 12) (det = +1)
    m_print = m.transform([[0, 1, 0, 0],
                           [0, 0, 1, 0],
                           [1, 0, 0, 12]])
    return m_print

# ==============================================================================
# 04: 608-ZZ Side-Mounted End Block (qty 2, leaves 2020 top face 100% clear)
# ==============================================================================
# Built in bar-local frame at u=300 end (bar 0..300, rail 0..300, bearing at u=302..309.5, center v=0, w=45).
# Print orientation: u=313 flat on bed -> (x_p, y_p, z_p) = (-v, w, 313 - u) (det = +1)
def build_04():
    # Bearing tower u=302..313, v=-17..17, w=23..45 + rounded top R17 about (v=0, w=45)
    tower = box(302, 313, -17, 17, 23, 45) + cyl_x(34.0, 302, 313, 0.0, 45.0)
    # Lower connector slab u=302..313, v=10..17, w=0..25
    conn = box(302, 313, 10, 17, 0, 25)
    # Side mounting arm u=260..302, v=10..17, w=0..20
    arm = box(260, 302, 10, 17, 0, 20)
    # Stiffening gusset on v=15.5..20 (clears car max v=13.5 by 2.0 mm, and stays at w>=20 so bolts at w=10 are open!)
    # Note: make tower outer edge flush to v=20 at w=20..52? No, connect v=15.5..17 on tower to arm!
    gus = prism_xz([(302, 20), (264, 20), (302, 54)], 15.0, 17.0)
    m = tower + conn + arm + gus
    # 2x M3 T-nut holes through side arm at u=270, 290, w=10
    for u in (270.0, 290.0):
        m -= cyl_y(M3, 9, 18, u, 10.0)
    # Bearing pocket Ø22.2 from front face u=302..309.5 (depth 7.5 mm for 7 mm 608-ZZ)
    m -= cyl_x(22.2, 301.0, 309.5, 0.0, 45.0)
    # Through bore Ø14.0 on back lip u=309.5..313
    m -= cyl_x(14.0, 309.0, 314.0, 0.0, 45.0)
    # Rotate into print orientation: u=313 on bed -> (-v, w, 313 - u) (det = +1)
    m_print = m.transform([[0, -1, 0, 0],
                           [0,  0, 1, 0],
                           [-1, 0, 0, 313]])
    return m_print

# ==============================================================================
# 05: 95 mm Y-to-X Gantry Riser with Integrated Tr8x2 Nut Pocket (qty 1)
# ==============================================================================
# Built in carriage-local frame:
#   X = global X (carY centered at X=10, screwY at X=10, Z=45, beam at X=15..315, Z=128..148)
#   Y = global Y - c_y (carY spans Y=-22.7..22.7, beam spans Y=-10..10)
#   Z = global Z (carY top = 33, beam underside = 128)
# Print orientation: flat +Y face (Y = +19) on bed -> (x_p, y_p, z_p) = (X, Z, 19 - Y) (det: +1? Wait: det([[1,0,0],[0,0,1],[0,-1,0]]) = +1!)
def build_05():
    # Carriage foot: X=-18..24, Y=-15..19, Z=33..39 (6 mm thick)
    foot = box(-18, 24, -15, 19, 33, 39)
    # Integrated Tr8x2 nut flange at Y=14..19 (5 mm thick, flush on Y=19 bed face!)
    # Centered at (X=10, Z=45), R=12 top, clipped flat at Z=33
    nut_fl = (box(-2, 22, 14, 19, 33, 45) + cyl_y(24.0, 14, 19, 10.0, 45.0)) ^ box(-3, 23, 13, 20, 33, 60)
    # Outer vertical riser column on -X side (X=-18..-4, clears screwY X=6..14 by 10 mm and Ø22 nut flange X=-1..21 by 3 mm!)
    # Spans Y=-10..19 (29 mm wide, flush on Y=19 bed face!), Z=33..128
    col = box(-18, -4, -10, 19, 33, 128)
    # Top saddle under beam (beam X=15..315, Z=128..148):
    # X=-18..54, Y=-10..19, Z=120..128 (8 mm thick)
    saddle = box(-18, 54, -10, 19, 120, 128)
    # Solid stiffening gusset under saddle (flush on Y=-10..19, so ZERO overhang on bed!):
    # From (X=-4, Z=80) to (X=20, Z=120), leaving X=26..54 open underneath for M3 T-nut bolts at X=26, 46!
    gus = prism_xz([(-4, 80), (20, 120), (-4, 120)], -10, 19)
    # Lower gusset connecting foot (X=-4, Z=39) to column? Already solid at X=-18..-4!
    m = foot + nut_fl + col + saddle + gus
    # 4x M3 carriage holes at (X=0, 20), (Y=-10, +10), Z=33..39
    for x in (0.0, 20.0):
        for y in (-10.0, 10.0):
            m -= cyl_z(M3, 32, 40, x, y)
    # Nut barrel bore Ø10.6 + 4x M3 on Ø16 BCD at 45 deg, centered at (X=10, Z=45)
    m -= cyl_y(10.6, 13, 20, 10.0, 45.0)
    for sx in (-5.657, 5.657):
        for sz in (-5.657, 5.657):
            m -= cyl_y(M3, 13, 20, 10.0 + sx, 45.0 + sz)
    # 2x M3 beam-bottom T-nut holes at (X=26, Y=0) and (X=46, Y=0), Z=120..128
    for x in (26.0, 46.0):
        m -= cyl_z(M3, 119, 129, x, 0.0)
    # Rotate into print orientation: Y=19 flat on bed -> (X, Z, 19 - Y), det = +1
    m_print = m.transform([[1,  0, 0, 0],
                           [0,  0, 1, 0],
                           [0, -1, 0, 19]])
    return m_print

# ==============================================================================
# 06: Right-Side X-Beam Support Leg with 608-ZZ Roller Clevis (qty 1, NEW)
# ==============================================================================
# Built in beam-local frame:
#   X = global X (beam ends at X=315, bar_R centered at X=330, top face Z=20)
#   Y = global Y - c_y (beam Y=-10..10)
#   Z = global Z (beam underside = 128, roller center = (330, 0, 31), bearing OD=22 -> bottom Z=20.0)
# Print orientation: upside-down on flat top face Z=128 -> (X, -Y, 128 - Z), det = +1
def build_06():
    # Top saddle bolted to bottom of beam: X=275..339, Y=-10..10, Z=120..128 (8 mm thick)
    saddle = box(275, 339, -10, 10, 120, 128)
    # Vertical leg X=321..339 (18 mm wide, centered on X=330), Y=-10..10, Z=44..120
    leg = box(321, 339, -10, 10, 44, 120)
    # 45 deg transition gusset from (X=321, Z=108) to (X=311, Z=120), leaving M3 holes at X=285, 305 clear!
    gus = prism_xz([(321, 108), (311, 120), (321, 120)], -10, 10)
    # Two clevis cheeks below Z=44 down to Z=23 (3 mm above bar_R Z=20), rounded bottom around (Y=0, Z=31)
    # Gap 7.6 mm (X=326.2..333.8) for 7.0 mm wide 608-ZZ bearing; cheeks X=321..326.2 and 333.8..339
    cheek_L = (box(321.0, 326.2, -10, 10, 31, 44) + cyl_x(20.0, 321.0, 326.2, 0.0, 31.0)) ^ box(320, 327, -11, 11, 23, 45)
    cheek_R = (box(333.8, 339.0, -10, 10, 31, 44) + cyl_x(20.0, 333.8, 339.0, 0.0, 31.0)) ^ box(333, 340, -11, 11, 23, 45)
    m = saddle + leg + gus + cheek_L + cheek_R
    # 2x M3 beam-bottom T-nut holes at X=285, 305, Y=0
    for x in (285.0, 305.0):
        m -= cyl_z(M3, 119, 129, x, 0.0)
    # Ø8.2 mm M8 steel bolt through-hole along X at (Y=0, Z=31.0)
    m -= cyl_x(M8, 320, 340, 0.0, 31.0)
    # Rotate upside-down: Z=128 flat on bed -> (X, -Y, 128 - Z), det = +1
    m_print = m.transform([[1,  0,  0, 0],
                           [0, -1,  0, 0],
                           [0,  0, -1, 128]])
    return m_print

# ==============================================================================
# 07: Ribbed ABS Vertical Workpiece Dipper Arm with Integrated Tr8x2 Nut (qty 1)
# ==============================================================================
# Built in X-carriage local frame:
#   X = global X - c_x (carX X=-22.7..22.7, 4x M3 at X=±10, Y=±10)
#   Y = global Y - c_y (carX Y=-13.5..13.5, screwX at Y=0, Z=173)
#   Z = global Z (carX top = 161, beam = 128..148, blank shelf = 56..64)
# Print orientation: flat +X face (X = +18) on bed -> (Y, Z, 18 - X), det = +1?
#   Check det([[0,1,0],[0,0,1],[-1,0,0]]): row0=(0,1,0), row1=(0,0,1), row2=(-1,0,0) -> det = -1!
#   Fix: (-Y, Z, 18 - X) -> det([[0,-1,0],[0,0,1],[-1,0,0]]) = +1!
def build_07():
    # Carriage foot & rearward bridge: X=-18..18, Y=-14..44, Z=161..167 (6 mm thick)
    foot = box(-18, 18, -14, 44, 161, 167)
    # Integrated Tr8x2 nut flange at X=13..18 (5 mm thick, flush with X=18 bed face!)
    # Centered at (Y=0, Z=173), R=12 top, clipped flat at Z=161
    nut_fl = (box(13, 18, -12, 12, 161, 173) + cyl_x(24.0, 13, 18, 0.0, 173.0)) ^ box(12, 19, -13, 13, 161, 188)
    # Vertical dipper stem dropping into tank: X=-18..18 (36 mm wide), Y=30..44 (14 mm thick), Z=56..161
    # (Clears beam Y=-10..10 by 20 mm, clears 03_X/04_X side arm Y=10..17 by 13 mm!)
    stem = box(-18, 18, 30, 44, 56, 161)
    # Top 45 deg stiffening gusset between bridge (Y=18..30, Z=161) and stem (Y=30, Z=149..161)
    # Keep Y<=18 clear for carX/beam? beam is at Y=-10..10, Z=128..148; 03_X/04_X is at Y=10..17, Z=128..148
    # So a gusset from (Y=30, Z=150) to (Y=19, Z=161) stays strictly Y>=19 and Z>=150 (clears beam & 03/04!)
    gus_top = prism_yz([(30, 150), (19, 161), (30, 161)], -18, 18)
    # Horizontal submerged blank-clamping shelf: X=-18..18, Y=44..72, Z=56..64 (8 mm thick)
    # Blank sits on top at Z=64..70 (submerged below 80 mm waterline, 25 mm above 608-2RS top Z=39!)
    shelf = box(-18, 18, 44, 72, 56, 64)
    # Bottom gusset between stem (Y=44, Z=64..78) and shelf (Y=44..52, Z=64) - outside blank clamp zone!
    gus_bot = prism_yz([(44, 64), (52, 64), (44, 76)], -18, 18)
    m = foot + nut_fl + stem + gus_top + shelf + gus_bot
    # Lightening truss window through stem along X (goes straight through Z_print -> ZERO overhang!)
    m -= box(-19, 19, 34, 40, 82, 144)
    # 4x M3 carriage holes at (X=±10, Y=±10), Z=161..167
    for sx in (-10.0, 10.0):
        for sy in (-10.0, 10.0):
            m -= cyl_z(M3, 160, 168, sx, sy)
    # Tr8x2 nut bore Ø10.6 + 4x M3 on Ø16 BCD at 45 deg, centered at (Y=0, Z=173)
    m -= cyl_x(10.6, 12, 19, 0.0, 173.0)
    for sy in (-5.657, 5.657):
        for sz in (-5.657, 5.657):
            m -= cyl_x(M3, 12, 19, sy, 173.0 + sz)
    # 2x M3 blank-clamping screw holes at (X=±11, Y=58), Z=56..64
    for sx in (-11.0, 11.0):
        m -= cyl_z(M3, 55, 65, sx, 58.0)
    # Central wire-entry clearance 45-deg V-notch on rear of shelf (16 mm mouth, 8 mm deep -> 0 overhang on bed!)
    cs_v = CrossSection([[(-8.0, 73.0), (0.0, 64.0), (8.0, 73.0)]])
    m -= Manifold.extrude(cs_v, 10.0).translate([0, 0, 55.0])
    # Rotate into print orientation: X=18 flat on bed -> (-Y, Z, 18 - X), det = +1
    m_print = m.transform([[ 0, -1, 0, 0],
                           [ 0,  0, 1, 0],
                           [-1,  0, 0, 18]])
    return m_print

# ==============================================================================
# 08: Dead-Plumb Upper MK8 Nozzle Holder (qty 1, 0.0 mm lateral offset!)
# ==============================================================================
# Built in wire-column local frame:
#   X = global X - xc (arm_up X=-10..10, nozzle dead on X=0.0!)
#   Y = global Y (arm_up Y=-20..280, cutting wire at Y=195.0, return wire at Y=217.0)
#   Z = global Z (arm_up underside = 300.0, nozzle bottom = 95.0)
# Print orientation: flat -X face (X = -10) on bed -> (Y, Z, X + 10), det = +1
def build_08():
    # Top mounting flange on underside of arm_up (Z=292..300, X=-10..10, Y=150..192)
    # Note: stays Y<=203 overall so it clears return wire (Y=217) by 14 mm!
    top = box(-10, 10, 150, 192, 292, 300)
    # Vertical ribbed drop stem at Y=174..188 (14 mm thick, X=-10..10), Z=95..292
    # Offset in front of Y=195 so the cutting wire has 100% open vertical threading access above the MK8 nozzle!
    stem = box(-10, 10, 174, 188, 95, 292)
    # Top 45 deg stiffening gusset from (Y=174, Z=278) to (Y=160, Z=292) -> leaves M3 holes at Y=158, 178?
    # Put M3 holes at Y=156 and Y=176? Wait: Y=176 is inside stem (174..188)!
    # Put 2x M3 holes at Y=154 and Y=168 (14 mm pitch) OR extend top flange forward to Y=144 and put holes at Y=150 and Y=170 (20 mm pitch)!
    top = box(-10, 10, 142, 188, 292, 300)
    # Gusset behind/under top flange? Put a small rib at Y=174..188 (already full stem) + small chamfer at Y=174, Z=284
    # Bottom MK8 nozzle boss centered DEAD ON (X=0.0, Y=195.0), Z=95..112 (17 mm tall for M6 MK8 threads!)
    # Connects smoothly to stem (Y=188) with a 45 deg gusset above Z=112 up to (Y=188, Z=126)
    boss = box(-10, 10, 186, 203, 95, 112)
    gus_bot = prism_yz([(188, 112), (203, 112), (188, 127)], -10, 10)
    m = top + stem + boss + gus_bot
    # Lightening windows through stem along X (ZERO overhang when printed on -X face!)
    for z0 in (136, 192, 240):
        m -= box(-11, 11, 178, 184, z0, z0 + 36)
    # 2x M3 T-nut holes through top flange at (X=0, Y=150) and (X=0, Y=170) (20 mm pitch, completely open below!)
    for y in (150.0, 170.0):
        m -= cyl_z(M3, 291, 301, 0.0, y)
    # Brass MK8 M6 nozzle tap hole Ø5.5 DEAD ON (X=0.0, Y=195.0)
    m -= cyl_z(MK8_TAP, 94, 113, 0.0, 195.0)
    # Rotate into print orientation: X=-10 flat on bed -> (Y, Z, X + 10), det = +1
    m_print = m.transform([[0, 1, 0, 0],
                           [0, 0, 1, 0],
                           [1, 0, 0, 10]])
    return m_print

# ==============================================================================
# 09: Submerged J-Arm Ceramic Bearing Guide (qty 1, 180-deg U-wrap, ZERO tank holes)
# ==============================================================================
# Built in wire-column local frame:
#   X = global X - xc (col X=-10..10, bearing centered on X=0.0!)
#   Y = global Y (col front face Y=280, tank rim outer Y=255.9, tank inner rear Y=248.8,
#                 return wire Y=217.0, bearing center Y=206.0, cutting wire Y=195.0)
#   Z = global Z (tank rim top = 102.8, bearing center Z=28.0, OD=22 -> bottom Z=17.0)
# Print orientation: UPSIDE-DOWN on flat arch top Z=124 -> (X, -Y, 124 - Z), det = +1
def build_09():
    # Upper arch spanning over tank rear rim (Z=110..124 -> 7.2 mm above rim Z=102.8!)
    # Y=229..280, X=-9..9 (18 mm wide)
    arch = box(-9, 9, 229, 280, 110, 124)
    # Rear mounting flange running DOWNWARD along col front face Y=272..280 (8 mm thick), Z=64..124
    # (Clears tank rim Y=255.9 by 16.1 mm, and grows straight UP when printed upside-down!)
    flange = box(-10, 10, 272, 280, 64, 124)
    # Small 45 deg gusset between arch underside (Z=110) and flange (Y=272, Z=98..110)
    gus_rear = prism_yz([(272, 98), (260, 110), (272, 110)], -9, 9)
    # Submerged vertical stem inside tank behind return wire:
    # Y=229..243 (14 mm thick -> clears return wire Y=217 by 12 mm, clears tank inner rear Y=248.8 by 5.8 mm!)
    # X=-9..9, Z=16..110
    stem = box(-9, 9, 229, 243, 16, 110)
    # Lower horizontal clevis cheeks for single 608-2RS ceramic bearing (Ø22x7, center Y=206, Z=28):
    # Cheeks at X=-9..-3.8 and X=3.8..9 (7.6 mm center gap -> 0.3 mm per side for 7 mm bearing,
    # AND open vertical slot for return wire at X=0, Y=217!)
    # 45-degree sloped upper transition from (Y=229, Z=62) to (Y=195, Z=28) so UPSIDE-DOWN printing is 100% support-free!
    cheek_pts = [(229, 16), (206, 16), (195, 22), (195, 34), (229, 68)]
    cheek_L = prism_yz(cheek_pts, -9.0, -3.8)
    cheek_R = prism_yz(cheek_pts,  3.8,  9.0)
    m = arch + flange + gus_rear + stem + cheek_L + cheek_R
    # 2x M3 T-nut holes through rear flange into col front face (Y=280) at Z=78, 98 (20 mm pitch)
    for z in (78.0, 98.0):
        m -= cyl_y(M3, 271, 281, 0.0, z)
    # Ø8.2 mm M8 steel bolt through-hole along X at (Y=206.0, Z=28.0)
    m -= cyl_x(M8, -10, 10, 206.0, 28.0)
    # Rotate upside-down: Z=124 flat on bed -> (X, -Y, 124 - Z), det = +1
    m_print = m.transform([[1,  0,  0, 0],
                           [0, -1,  0, 0],
                           [0,  0, -1, 124]])
    return m_print

# ==============================================================================
# 10: Worm Motor 2020 Mount (qty 1, kept compatible, held until motor arrives)
# ==============================================================================
def build_10():
    m = box(0, 55, 0, 45, 0, 5)
    for y in (22.5 - 10, 22.5 + 10):
        m -= cyl_z(M3, -1, 6, 6.5, y)
    cx, cy = 32.0, 22.5
    for dx in (-16.5, 16.5):
        for dy in (-9.0, 9.0):
            m -= slot_z(7.0, M3, -1, 6, cx + dx, cy + dy, along="x")
    m -= cyl_z(10.0, -1, 6, cx, cy)
    return m

# ==============================================================================
# 11-14: Zero-Cantilever Rear-Column Electronics Housings (Power + Logic T-Joint)
# ==============================================================================
# Both boxes have cavity 72 x 52 mm (perfboard 50x70 mm on 8 mm standoffs at ±32, ±22).
# Both print flat on their backplate (Z_print = 0), which bolts flush against col rear face Y=300!
FLOOR = 5.0   # Reinforced 5 mm structural backplate!
WALL = 2.8
CX, CY = 72.0, 52.0
OX, OY = CX / 2 + WALL, CY / 2 + WALL     # 38.8, 28.8
LUGX, LUGY = OX + 2.0, OY + 2.0           # 40.8, 30.8
SO_H = 8.0; BT = 1.6; TH = 48.0

def exit_parts(wx, n):
    """Support-free angled zip-tie strain-relief exit comb on local -x wall (x = -wx)."""
    pitch = 12.5
    ys = [(i - (n - 1) / 2) * pitch for i in range(n)]
    B = (n - 1) / 2 * pitch + 5.75 + 3.0
    bossH = 28.0; bt = 8.0; gap = 5.5; pt = 3.0; ph = 15.0
    boss = box(-wx - bt, -wx + 1.0, -B, B, 0, bossH)
    cuts = []
    xin = -(wx - WALL); zin = 22.0 + (FLOOR - 2.4)
    for y in ys:
        c = Manifold.cube((30, 4.5, 4.5), True)
        c = c.translate((15 - 3, 0, 0))
        c = c.rotate((0, 180 - TH, 0)).translate((xin, y, zin))
        cuts.append(c)
    xf = -wx - bt
    plate = box(xf - gap - pt, xf - gap, -B, B, 0, ph)
    for y in ys:
        for s in (-1, 1):
            plate -= box(xf - gap - pt - 1, xf - gap + 1, y + s * 3.75 - 2.0, y + s * 3.75 + 2.0, 2.5, 4.5)
    ribs = [box(xf - gap - pt, xf + 0.5, B - 3.0, B, 0, ph),
            box(xf - gap - pt, xf + 0.5, -B, -B + 3.0, 0, ph)]
    return boss, cuts, [plate] + ribs

def add_perfboard_internals(m):
    for sx in (-1, 1):
        for sy in (-1, 1):
            so = cyl_z(5.5, FLOOR - 0.2, FLOOR + SO_H, sx * 32, sy * 22, 48) - cyl_z(2.0, FLOOR + 1.0, FLOOR + SO_H + 1, sx * 32, sy * 22, 24)
            m += so
            zt = FLOOR + SO_H + BT + 2.0
            lx = sorted((sx * 35.2, sx * 36.2)); ly = sorted((sy * 19.0, sy * 26.2))
            m += box(lx[0], lx[1], ly[0], ly[1], FLOOR - 0.2, zt)
            lx = sorted((sx * 29.0, sx * 36.2)); ly = sorted((sy * 25.2, sy * 26.2))
            m += box(lx[0], lx[1], ly[0], ly[1], FLOOR - 0.2, zt)
    return m

def build_11():
    """Power Board vertical-column box base: 42 mm interior, top & bottom col tabs (zero cantilever!).
    Print frame: X -> global X - xc, Y -> global Z - z_center (z_center=148.8), Z -> global Y - 300.
    """
    H = FLOOR + 42.0  # 47.0
    m = box(-OX, OX, -OY, OY, 0, H)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m += cyl_z(8.0, 0, H, sx * LUGX, sy * LUGY, 48)
    # Zero-cantilever vertical column tabs on -Y (bottom, global Z=108..120) and +Y (top, global Z=177.6..190)
    # Box Y is -28.8..+28.8 -> tabs extend to ±41.8 (13 mm tab, 20 mm wide centered on col X=0)
    m += box(-10, 10, -41.8, -OY + 1, 0, FLOOR)
    m += box(-10, 10, OY - 1, 41.8, 0, FLOOR)
    # 4-wire angled strain-relief exit comb on -X wall
    boss, cuts, post = exit_parts(OX, 4)
    m += boss
    # Hollow cavity
    m -= box(-CX / 2, CX / 2, -CY / 2, CY / 2, FLOOR, H + 1)
    for c in cuts:
        m -= c
    # 2x M3 T-nut holes in vertical column tabs at Y = ±35.8 (71.6 mm span, centered on col)
    for sy in (-35.8, 35.8):
        m -= cyl_z(M3, -1, FLOOR + 1, 0.0, sy)
    # 4x lid self-tap pilots
    for sx in (-1, 1):
        for sy in (-1, 1):
            m -= cyl_z(M3_TAP, H - 14.0, H + 1, sx * LUGX, sy * LUGY, 32)
    # 3 downward-louvered cooling vents on +X wall (48 deg -> support-free)
    for zc in (24.0, 30.0, 36.0):
        s = Manifold.cube((8, 24, 2.0), True).rotate((0, TH, 0)).translate((OX - WALL / 2, 0, zc))
        m -= s
    m = add_perfboard_internals(m)
    for p in post:
        m += p
    return m

def build_13():
    """Logic Board structural T-joint box base: 28 mm interior, 5 mm structural T-plate back wall
    bolting across BOTH bar_Rr (3x M3 on 20 mm pitch) AND col (2x M3 on 20 mm pitch)!
    Print frame: X -> global X - xc, Y -> global Z - 48.8 (so global Z=0 is Y=-48.8, box Z=20..77.6 is Y=-28.8..+28.8), Z -> global Y - 300.
    """
    H = FLOOR + 28.0  # 33.0
    m = box(-OX, OX, -OY, OY, 0, H)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m += cyl_z(8.0, 0, H, sx * LUGX, sy * LUGY, 48)
    # Integrated structural T-plate horizontal bar on bar_Rr (global Z=0..20 -> local Y=-48.8..-28.8), 60 mm wide (X=-30..30), 5 mm thick
    # Plus corner gusset shoulders connecting horizontal bar cleanly into box bottom
    m += box(-30, 30, -48.8, -OY + 1.0, 0, FLOOR)
    # 5-wire angled strain-relief exit comb on +Y wall (global +Z top wall, extends to Y=+28.8+16.5=+45.3 -> global Z=94.1, 13.9 mm clear of 11!)
    boss, cuts, post = exit_parts(OY, 5)
    # exit_parts is on -X; rotate -90 deg about Z maps -X -> +Y!
    m += boss.rotate((0, 0, -90))
    # Hollow cavity
    m -= box(-CX / 2, CX / 2, -CY / 2, CY / 2, FLOOR, H + 1)
    for c in cuts:
        m -= c.rotate((0, 0, -90))
    # 3x M3 T-nut holes on bar_Rr (20 mm pitch: X=-20, 0, +20, global Z=10 -> local Y=-38.8)
    for x in (-20.0, 0.0, 20.0):
        m -= cyl_z(M3, -1, FLOOR + 1, x, -38.8)
    # 2x M3 T-nut holes through reinforced 5 mm back wall into col (20 mm pitch: global Z=40, 60 -> local Y=-8.8, +11.2)
    for y in (-8.8, 11.2):
        m -= cyl_z(M3, -1, FLOOR + 1, 0.0, y)
    # 4x lid self-tap pilots
    for sx in (-1, 1):
        for sy in (-1, 1):
            m -= cyl_z(M3_TAP, H - 14.0, H + 1, sx * LUGX, sy * LUGY, 32)
    # Chamfered Pico USB cutout on -X side wall (45 deg top bevel -> support-free)
    pts = []
    for x in (-OX - 1, -OX + WALL + 0.5):
        for (y, z) in [(-7, 21.6), (7, 21.6), (7, 28.6), (4, 31.6), (-4, 31.6), (-7, 28.6)]:
            pts.append((x, 6.0 + y, z))
    m -= Manifold.hull_points(pts)
    m = add_perfboard_internals(m)
    for p in post:
        m += p.rotate((0, 0, -90))
    return m

def build_lid(kind):
    pl = box(-LUGX, LUGX, -LUGY, LUGY, 0, 3.0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            pl += cyl_z(8.0, 0, 3.0, sx * LUGX, sy * LUGY, 48)
    for sx in (-1, 1):
        for sy in (-1, 1):
            pl -= cyl_z(M3, -1, 4, sx * LUGX, sy * LUGY, 32)
    sk = box(-LUGX, LUGX, -LUGY, LUGY, 3.0, 9.0) - box(-OX - 0.4, OX + 0.4, -OY - 0.4, OY + 0.4, 2.9, 9.1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            sk -= cyl_z(9.2, 0, 10, sx * LUGX, sy * LUGY, 48)
    if kind == "power":
        # relief on +X wall (flips to base -X when lid is placed upright!) for 4-wire exit boss
        sk -= box(OX - 1, OX + 3, -28.0, 28.0, 0, 10)
    else:
        # relief on +X wall (flips to base -X) for USB cutout and +Y wall (stays +Y!) for 5-wire exit boss
        sk -= box(OX - 1, OX + 3, 6.0 - 8.5, 6.0 + 8.5, 0, 10)
        sk -= box(-34.8, 34.8, OY - 1, OY + 3, 0, 10)
    lip = box(-35.7, 35.7, -25.7, 25.7, 2.9, 6.0) - box(-33.7, 33.7, -23.7, 23.7, 2.8, 6.1)
    return pl + sk + lip

parts = [
    ("03_nema17_end_mount_x2.stl",              build_03,              2),
    ("04_608zz_end_block_x2.stl",               build_04,              2),
    ("05_y_riser_integrated_nut_x1.stl",        build_05,              1),
    ("06_x_beam_right_roller_leg_x1.stl",       build_06,              1),
    ("07_x_workpiece_dipper_arm_x1.stl",        build_07,              1),
    ("08_upper_mk8_nozzle_holder_x1.stl",       build_08,              1),
    ("09_lower_j_arm_ceramic_guide_x1.stl",     build_09,              1),
    ("10_worm_motor_2020_mount_x1.stl",         build_10,              1),
    ("11_power_board_vertical_box_base_x1.stl", build_11,              1),
    ("12_power_board_vertical_box_lid_x1.stl",  lambda: build_lid("power"), 1),
    ("13_logic_board_tjoint_box_base_x1.stl",   build_13,              1),
    ("14_logic_board_tjoint_box_lid_x1.stl",    lambda: build_lid("logic"), 1),
]

summary = []
all_ok = True
for name, fn, qty in parts:
    m = fn()
    tm = to_trimesh(m)
    # Record translation applied by drop_to_bed so scene_rev2 knows exact offset!
    b0 = tm.bounds[0].copy()
    tm = drop_to_bed(tm)
    tm.export(OUT + name)
    bodies = len(tm.split(only_watertight=False))
    ovh = check_overhangs(tm)
    ok = tm.is_watertight and tm.is_winding_consistent and bodies == 1 and abs(tm.bounds[0][2]) < 1e-4 and len(ovh) == 0
    if not ok:
        all_ok = False
    rec = dict(
        file=name, qty=qty, watertight=bool(tm.is_watertight), winding=bool(tm.is_winding_consistent),
        bodies=bodies, zmin=round(float(tm.bounds[0][2]), 4),
        extents=[round(float(v), 2) for v in tm.extents],
        vol_cm3=round(float(tm.volume / 1000.0), 2),
        est_abs_g=round(float(tm.volume / 1000.0 * 1.04 * 0.55), 1),
        drop_shift=[round(float(v), 4) for v in b0],
        overhangs_gt8mm=ovh,
        ok=ok,
    )
    summary.append(rec)
    print(f"{'PASS' if ok else 'FAIL'} {name:42s} bodies={bodies} wt={tm.is_watertight} wc={tm.is_winding_consistent} ext={rec['extents']} vol={rec['vol_cm3']}cm3 ovh={ovh}")

with open(OUT + "build_summary.json", "w") as f:
    json.dump(summary, f, indent=2)
print("\nALL 12 PARTS PASS:", all_ok)
