import re
P = 'project files'
s = open(P).read()

# ---------- r3_07 ----------
old_start = s.index('def tslot_y(m, xc, y0, y1):')
old_end = s.index('def build_07b():')
new07 = '''# ---- Rev 3.6d: true 2020 M3 T-nut slots (slide-in T-nuts) replace the narrow hex-nut slots (3.4 mouth / 6.0 channel, open bottom) ----
TN_MOUTH = 6.3        # top mouth width (T-nut neck 6.0)
TN_CHAN = 11.2        # bottom channel width (T-nut base ~10 wide)
TN_FLOOR = 1.8        # solid floor under the channel (closed bottom, Z 33.0..34.8)
TN_CHAN_H = 4.2       # channel depth / height (Z 34.8..39.0); lips Z 39.0..41.0 = 2.0 thick
TN_POCK = 11.2        # top drop-in loading pocket, 11.2 x 11.2, at one end of every slot (slide-in T-nuts cannot twist in)
TN_WALL = 3.0         # minimum wall beside the 11.2 channel
TN_Z0 = LZ0 + TN_FLOOR                 # 34.8 channel floor
TN_Z1 = LZ0 + TN_FLOOR + TN_CHAN_H     # 39.0 channel roof / lip underside
SIDE_BAR_W_36D = 20.1    # side bars thickened inward: left X 56.2..76.3, right X 223.7..243.8 (outer wall 5.9, inner wall 3.0)
FRONT_BAR_T_36D = 17.2   # front bar thickened inward to Y 115.95 (slot centre moved to yt+8.6 so outer wall is 3.0, inner wall 3.0)
FRONT_SLOT_YC = 8.6      # front T-slot centre offset from yt (was 7.0)
def tslot_y(m, xc, y0, y1, pocket_end="lo"):
    """slot running along Y; pocket_end = which end gets the 11.2 x 11.2 top drop-in pocket"""
    m -= box(xc - TN_CHAN / 2, xc + TN_CHAN / 2, y0, y1, TN_Z0, TN_Z1)
    m -= box(xc - TN_MOUTH / 2, xc + TN_MOUTH / 2, y0, y1, TN_Z1 - 0.01, LZ1 + 1)
    p0, p1 = (y0, y0 + TN_POCK) if pocket_end == "lo" else (y1 - TN_POCK, y1)
    m -= box(xc - TN_CHAN / 2, xc + TN_CHAN / 2, p0, p1, TN_Z0, LZ1 + 1)
    return m
def tslot_x(m, yc, x0, x1, pocket_end="lo"):
    """slot running along X; pocket_end = which end gets the 11.2 x 11.2 top drop-in pocket"""
    m -= box(x0, x1, yc - TN_CHAN / 2, yc + TN_CHAN / 2, TN_Z0, TN_Z1)
    m -= box(x0, x1, yc - TN_MOUTH / 2, yc + TN_MOUTH / 2, TN_Z1 - 0.01, LZ1 + 1)
    p0, p1 = (x0, x0 + TN_POCK) if pocket_end == "lo" else (x1 - TN_POCK, x1)
    m -= box(p0, p1, yc - TN_CHAN / 2, yc + TN_CHAN / 2, TN_Z0, LZ1 + 1)
    return m
SIDE_SLOT_X = (TB_X0 + LEG_W + 4.5, TB_X1 - LEG_W - 4.5)      # side T-slot centres (inboard of the leg screws)
FRONT_SLOTS = ((61.0, 102.5), (106.5, 148.0), (152.0, 193.5), (197.5, 239.0))
# drop-in pocket ends: side slots load at their front (-Y) end; front slots 1 and 4 load at their inner ends (away from the r3_07b clamps at X 68.2 / 231.8)
FRONT_POCKET_ENDS = ("hi", "lo", "lo", "lo")
def build_07():
    yt = YT_NOM
    m = box(TB_X0, TB_X0 + SIDE_BAR_W_36D, yt, yt + SIDE_BAR_L, LZ0, LZ1) + box(TB_X1 - SIDE_BAR_W_36D, TB_X1, yt, yt + SIDE_BAR_L, LZ0, LZ1)
    m += box(TB_X0, TB_X1, yt, yt + FRONT_BAR_T_36D, LZ0, LZ1)
    for xc in SIDE_SLOT_X:
        m = tslot_y(m, xc, yt + 22, yt + 46, "lo")
        m = tslot_y(m, xc, yt + 50, yt + 74, "lo")
    for (x0, x1), pe in zip(FRONT_SLOTS, FRONT_POCKET_ENDS):
        m = tslot_x(m, yt + FRONT_SLOT_YC, x0, x1, pe)
    cb = lambda m_, x, y: m_ - cyl_z(M3, LZ0 - 1, LZ1 + 1, x, y) - cyl_z(6.5, LZ0 - 1, LZ0 + 2.0, x, y)
    for dy in (-16.0, 16.0):
        m = cb(m, TB_X0 + LEG_W / 2, CY0 + dy + (yt - YT_NOM))
        m = cb(m, TB_X1 - LEG_W / 2, CY0 + dy + (yt - YT_NOM))
    return m

'''
s = s[:old_start] + new07 + s[old_end:]

# ---------- r3_08 ----------
old = '''    for xx in TK_MOUNT_X:
        m -= tear_y(CN_BORE, H_Y0 - 1, H_Y1 + 1, xx, TK_MOUNT_Z)        # Rev 3.6: 3.3 mm through-bores for 2 x M3x16 from r3_10 flange
        m -= hexprism_y(CN_AF, H_Y1 - CN_H, H_Y1 + 0.2, xx, TK_MOUNT_Z) # Rev 3.6: 5.80 mm AF x 2.80 deep recessed hex captive-nut pockets on hanger rear (Y 297.2..300)
'''
assert old in s
new = '''    # Rev 3.6d: r3_10 now bolts with 2 x M3x12 at X 167.0, Z 144.0 / 182.0 (38 mm vertical spread) into side-entry 5.80 mm captive-nut slots
    for zz in TK_MOUNT_Z_36D:
        m -= tear_y(CN_BORE, H_Y0 - 1, H_Y1 + 1, TK_MOUNT_X_36D, zz)             # 3.3 mm through-bore
        m -= box(TK_MOUNT_X_36D - 3.2, XC + 24.2, TK_SLOT_Y0_36D, TK_SLOT_Y0_36D + CN_H, zz - CN_AF / 2, zz + CN_AF / 2)  # slot Y 294.6..297.4, open on +X edge X 174
'''
s = s.replace(old, new)

# ---------- r3_10 ----------
old_start = s.index('# ================= 10 worm gearmotor take-up bracket =================')
old_end = s.index('def build_15():')
new10 = '''# ================= 10 worm gearmotor take-up bracket =================
# ---- Rev 3.6: clean redesign from scratch for the upright 5840-31ZY ----
TKM_XF = 134.0                      # mounting-boss contact plane (print bed in xface)
TKM_XP1 = 139.6                     # plate +X face (5.6 mm plate)
TK_MOUNT_X = (146.0, 154.5)         # Rev 3.6 pair (retired in Rev 3.6d)
TK_MOUNT_Z = 178.0
TK_FOOT_Y0 = 284.0
TK_FOOT_X1 = 159.5
TK_FOOT_Z0, TK_FOOT_Z1 = 173.8, 182.2
# ---- Rev 3.6d: wide vertical M3 spread on a right-hand flange, clear of all 4 M4 gearbox bolts ----
TK_MOUNT_X_36D = 167.0              # bolt column on the right flange (X 162..172)
TK_MOUNT_Z_36D = (144.0, 182.0)     # bottom / top M3x12, 38.0 mm vertical spread
TK_SLOT_Y0_36D = 294.6              # captive-nut slot Y 294.6..297.4 in r3_08 (2.6 mm front wall, 2.6 mm rear wall)
TK_FL_Y0 = 287.0                    # flange front face: 5.8 mm behind the top-rear M4 axis (Y 281.2) -> M4 access corridor clear
TK_FL_X0, TK_FL_X1 = 162.0, 172.0   # right flange (p09 ends at X 160)
TK_FL_Z0, TK_FL_Z1 = 138.0, 183.5   # below the supply-wire fan (Z >= 183.9)
TK_WEB_Z0 = 158.0                   # connecting web bottom, 2.0 above r3_09 top (Z 156)
def build_10():
    """Rev 3.6d take-up bracket for the upright 5840-31ZY worm gearmotor (separate printed part from r3_08d).
    - Motor plate unchanged in outline (X 134.0..139.6, Y 246..292, Z 131.5..186.5, R6 corners), flush against r3_08 hanger (Y 292).
    - Rev 3.6 top-rear flange (Y 284..292, Z 173.8..182.2) removed: it blocked straight +X access to the top-rear M4 gearbox bolt.
    - New rear mounting flange on the RIGHT side of the hanger front: X 162..172, Y 287..292 (5.0 thick), Z 138..183.5, joined to the
      motor plate by a rear web X 134..162, Y 287..292, Z 158..183.5 (notched around the two cradle tie bolt heads).
    - 2 x M3x12 at X 167.0, Z 144.0 and 182.0 (38.0 mm vertical spread), heads on flange front Y 287, through the 8 mm hanger into
      side-entry 5.80 mm captive-nut slots in r3_08 (Y 294.6..297.4, open on the +X edge); tip at Y 299.0.
    - 4 x M4 clearance (dia 4.3) on 40 x 28 pattern with dia 8.4 x 2.5 counterbores on +X face; dia 18 shaft bore.
    - Prints xface (X 134.0 motor face on bed, +X print-up), support-free."""
    import shapely.geometry as sg
    r_c = 6.0
    plate_2d = sg.box(246.0 + r_c, 131.5 + r_c, 292.0 - r_c, 186.5 - r_c).buffer(r_c, resolution=16)
    rear_strip = sg.box(282.0, 137.5, 292.0, 186.5)
    plate_2d = plate_2d.union(rear_strip)
    m = prism_yz(list(plate_2d.exterior.coords)[:-1], TKM_XF, TKM_XP1)
    # rear web + right flange (constant Y 287..292 slab)
    m += box(TKM_XF, TK_FL_X1, TK_FL_Y0, 292.0, TK_WEB_Z0, TK_FL_Z1)
    m += box(TK_FL_X0, TK_FL_X1, TK_FL_Y0, 292.0, TK_FL_Z0, TK_WEB_Z0 + 0.01)
    # notches for the cradle tie bolt heads (X 140.2..145.8 and 154.2..159.8, Y 289..292, Z 168.1..173.6), 0.4..0.5 mm clearance
    for xa, xb in ((139.8, 146.3), (153.7, 160.2)):
        m -= box(xa, xb, 288.8, 292.2, 167.6, 174.1)
    # 2 x M3 mounting holes (teardrop pointing +X for xface print)
    for zz in TK_MOUNT_Z_36D:
        m -= tear_y(CN_BORE, TK_FL_Y0 - 1, 293.0, TK_MOUNT_X_36D, zz, 1.0, 0.0)
    # Shaft bore + 4 x M4 holes with round 8.4 x 2.5 button-head counterbores on +X face
    m -= cyl_x(18.0, TKM_XF - 1, TKM_XP1 + 1, TK_Y, TK_Z)
    for dy in (-14.0, 14.0):
        for dz in (-11.0, 29.0):
            m -= cyl_x(4.3, TKM_XF - 1, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz)
            m -= cyl_x(8.4, TKM_XP1 - 2.5, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz)
    m -= wire_fan(True, mx=3.0, mz=3.0)
    return m

'''
s = s[:old_start] + new10 + s[old_end:]
open(P, 'w').write(s)
print('patched')
