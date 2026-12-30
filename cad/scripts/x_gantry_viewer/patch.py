p = "project files"
s = open(p).read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

# ---- r3_08: through holes for the r3_10 mounting foot ----
rep("""    for xx in CRADLE_TIE_X:
        m -= tear_y(M3, H_Y0 - 1, H_Y1 + 1, xx, CRADLE_TIE_Z)           # cradle tie screws pass through the hanger plate
    return m""",
"""    for xx in CRADLE_TIE_X:
        m -= tear_y(M3, H_Y0 - 1, H_Y1 + 1, xx, CRADLE_TIE_Z)           # cradle tie screws pass through the hanger plate
    for xx in TK_MOUNT_X:
        m -= tear_y(M3, H_Y0 - 1, H_Y1 + 1, xx, TK_MOUNT_Z)             # Rev 3.5e: M3 x 20 through bolts from the r3_10 foot, nuts on the hanger back face (X is print-up)
    return m""")

# ---- r3_08d: drop the old vertical take-up screws, straight nose ----
rep("""    for xx, yy in TK_BOLTS:
        m -= tear_z(M3, ARM_Z0 - 1, ARM_Z1 + 1, xx, yy, 0.0, -1.0)      # take-up bracket screws from the top; Rev 3.5 yrear print, teardrop toward -Y
""",
"""    # Rev 3.5e: old vertical take-up screws (X 129 / 134, Y 288) removed; r3_10 now bolts to the r3_08 hanger plate
""")
rep("""    # side profile tapers from full 40 mm height at Y 222 down to Z 206 at the nose, with a rounded nose (R 6 about Y 185.5, Z 200).
    prof = [(120.0, 187.0), (179.5, 187.0), (179.5, 200.0)]
    for k in range(1, 17):
        a = math.pi - k * (math.pi / 2) / 16
        prof.append((185.5 + 6.0 * math.cos(a), 200.0 + 6.0 * math.sin(a)))
    prof += [(222.0, 228.0),""",
"""    # side profile tapers from full 40 mm height at Y 222 down to Z 206 at the nose, with a rounded nose (R 6 about Y 185.5, Z 200).
    # Rev 3.5e: rounded nose (which bulged up to Z 206.9 above the straight taper line) replaced by one straight taper from the nose top (Y 179.5, Z 200) to (Y 222, Z 228).
    prof = [(120.0, 187.0), (179.5, 187.0), (179.5, 200.0)]
    prof += [(222.0, 228.0),""")

# ---- r3_08c: solid, single (lower power) nozzle ----
rep("""    m = top + stem + fork + nozzle_boss(LEDGE_Z, YW - 6.0, s1) + nozzle_boss(G_LEDGE_Z, YW - 6.0, s1)
    for z0, z1 in ((104, 134), (150, 176)):
        m -= box(XC - 11, XC + 11, s0 + 3.0, s1 - 3.0, z0, z1)
""",
"""    # Rev 3.5e: upper guide nozzle boss (G_LEDGE_Z) removed, only the lower power-feed MK8 nozzle (LEDGE_Z, tip Z 95) stays;
    # the two side-open weight-saving pockets in the stem (Z 104..134 and Z 150..176) removed so the stem is solid.
    m = top + stem + fork + nozzle_boss(LEDGE_Z, YW - 6.0, s1)
""")

# ---- r3_10 ----
old10_start = s.index("def build_10():")
old10_end = s.index("def build_15():")
new10 = '''# Rev 3.5e: r3_10 mounting foot bolted to the r3_08 hanger plate front face (Y 292) with 2 x M3 x 20 through bolts, nuts on the hanger back (Y 300)
TK_MOUNT_X = (143.5, 153.5)
TK_MOUNT_Z = 178.0
TK_FOOT_Y0 = 284.5                  # foot 7.5 thick in Y
TK_FOOT_X1 = 158.5
TK_FOOT_Z0, TK_FOOT_Z1 = 172.5, 183.5
def build_10():
    """Rev 3.5e take-up bracket for the upright 5840-31ZY (motor cylinder up, Z 188..250, passing through a side notch in r3_08d).
    Vertical side plate X 134.0..139.6 (motor mounting face on -X), Y 240..292, Z 123..188. Rev 3.5e: the old thin top lip
    (X 110..139.6, Y 287.3..292, Z 182..188, screwed up into r3_08d) is replaced by a 7.5 mm thick mounting foot on the +X side of the plate,
    X 134..158.5, Y 284.5..292, Z 172.5..183.5, flush on the r3_08 hanger front face, with 2 x dia 3.4 at X 143.5 / 153.5, Z 178 and a 45 deg
    gusset under the foot down to Z 165 (clear of the take-up spool, top Z 164). 4 x M4 clearance dia 4.3 on the 40 x 28 pattern with round
    dia 8.4 x 2.5 counterbores on the +X face for M4 button heads (were hex nut pockets AF 7.4); dia 18 shaft / bearing-boss clearance.
    Prints with the +X face on the bed (xface_r)."""
    m = box(TKM_XF, TKM_XP1, 240.0, 292.0, 123.0, ARM_Z0)
    m += box(TKM_XF, TK_FOOT_X1, TK_FOOT_Y0, 292.0, TK_FOOT_Z0, TK_FOOT_Z1)
    g0 = TK_FOOT_Z0 - 7.5
    m += prism_xz([(TKM_XP1 - 0.01, g0), (TKM_XP1 - 0.01, TK_FOOT_Z0 + 0.01), (TKM_XP1 + 7.5, TK_FOOT_Z0 + 0.01)], TK_FOOT_Y0, 292.0)
    for xx in TK_MOUNT_X:
        m -= tear_y(M3, TK_FOOT_Y0 - 1, 293.0, xx, TK_MOUNT_Z, -1.0, 0.0)   # xface_r print: print-up is -X
    m -= cyl_x(18.0, TKM_XF - 1, TKM_XP1 + 1, TK_Y, TK_Z)
    for dy in (-14.0, 14.0):
        for dz in (-11.0, 29.0):
            m -= cyl_x(4.3, TKM_XF - 1, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz)
            m -= cyl_x(8.4, TKM_XP1 - 2.5, TKM_XP1 + 1, TK_Y + dy, TK_Z + dz)
    m -= wire_fan(True, mx=3.0, mz=3.0)          # supply-wire fan relief, gable roof for print-up +X
    return m

'''
s = s[:old10_start] + new10 + s[old10_end:]
open(p, "w").write(s)
print("patched")
