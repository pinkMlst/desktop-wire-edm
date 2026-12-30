
P = "project files"
s = open(P + "scene_rev3.py").read()
def rep(a, b, cnt=1):
    global s
    assert a in s, a[:60]
    s = s.replace(a, b, cnt)
# helpers
rep("def tank_items(", '''def seg3(p0, p1, d=0.8):
    return from_tm(trimesh.creation.cylinder(radius=d/2, segment=[list(map(float, p0)), list(map(float, p1))], sections=16))
def poly3(pts, d=0.8):
    m = None
    for a, b in zip(pts[:-1], pts[1:]):
        s_ = seg3(a, b, d); m = s_ if m is None else m + s_
    return m
def arc_pts(c, R, a0, a1, f, n=10):
    return [f(c[0] + R*math.cos(math.radians(a)), c[1] + R*math.sin(math.radians(a))) for a in np.linspace(a0, a1, n)]
P_TOP_Z = G_LEDGE_Z + HEX_H + TH
def wire_polys(xw):
    """supply wire polylines: static (spool -> F1), span (F1 -> F2, stretches with X), carriage (F2 -> hanger -> F3 -> plumb)"""
    sp = SPOOL
    stat = [(sp["xs"], sp["y"], Z_RUN), (F1[0] + F_R, F1[1], Z_RUN)] + arc_pts(F1, F_R, 0, -90, lambda a, b: (a, b, Z_RUN))
    span = [(F1[0], Y_RUN, Z_RUN), (xw + F2_DX, Y_RUN, Z_RUN)]
    f2c = (xw + F2_DX, F2_Y)
    carr = arc_pts(f2c, F_R, 90, 180, lambda a, b: (a, b, Z_RUN)) + [(xw, F3_Y, Z_RUN)] \\
        + arc_pts((F3_Y, F3_Z), F_R, 90, 180, lambda a, b: (xw, a, b)) + [(xw, YW, P_TOP_Z)]
    return stat, span, carr

def tank_items(''')
# posts -> columns + T plates
i = s.index('    add("post_L"'); j = s.index('    # ---------------- electronics')
s = s[:i] + '''    for sd, cx_ in COL_X.items():
        add("col_" + sd, box(cx_ - 10, cx_ + 10, YB - 10, YB + 10, COL_Z0, COL_Z1), "bar", COL["bar"], "", "2020 column %s (cut 108.0 mm)" % sd, "Frame")
    T02 = sr.load_stl(sr.STL_R1 + "02_2020_t_plate_x6.stl")
    def tplate(cx_, top):
        tq = T02.copy(); Mx = np.eye(4)
        Mx[:3, :] = [[0, 1, 0, cx_ - 30], [0, 0, -1, YB - 10], [-1, 0, 0, 148.0]] if top else [[0, -1, 0, cx_ + 30], [0, 0, -1, YB - 10], [1, 0, 0, 0.0]]
        tq.apply_transform(Mx); return from_tm(tq)
    for sd, cx_ in COL_X.items():
        add("tpl_top_" + sd, tplate(cx_, True), "plate", COL["plate"], "", "02 T plate, front, column-to-beam (%s)" % sd, "Frame", "02")
        add("tpl_bot_" + sd, tplate(cx_, False), "plate", COL["plate"], "", "02 T plate, front, column-to-base (%s)" % sd, "Frame", "02")
''' + s[j:]
# strips -> gussets
rep('add("strip_a", B.build_strip(XC - 90.0, XC), "print", COL["post"], "", "r3_02a stand-off strip", "Electronics Boxes", "r3_02a")',
    'add("gus_L", B.build_gusset("L"), "print", COL["post"], "", "r3_02a rear gusset (L)", "Electronics Boxes", "r3_02a")')
rep('add("strip_b", B.build_strip(XC + 5.0, XC + 105.0), "print", COL["post"], "", "r3_02b stand-off strip", "Electronics Boxes", "r3_02b")',
    'add("gus_R", B.build_gusset("R"), "print", COL["post"], "", "r3_02b rear gusset (R)", "Electronics Boxes", "r3_02b")')
rep('    add("p08b", B.build_08b(), "print", COL["cframe"], "x", "r3_08b supply spool yoke", G, "r3_08b")\n', '')
# spool block
i = s.index("    # supply spool, axle"); j = s.index("    # take-up")
SG = "Stationary Wire Supply"
s = s[:i] + '''    # ---- Rev 3.2 stationary wire supply (shelf on the beam front, cradle, spool, F1; F2 / F3 on the C-frame) ----
    SGP = "Stationary Wire Supply"
    add("p17", B.build_17(), "print", COL["post"], "", "r3_17 spool shelf bracket", SGP, "r3_17")
    add("p17b", B.build_17b(), "print", COL["post"], "", "r3_17b spool cradle", SGP, "r3_17b")
    xs_, ys_, zs_ = SPOOL["xs"], SPOOL["y"], SPOOL["z"]
    ax0 = xs_ + YOKE_X0 - CHEEK_T - 5.3; ax1 = xs_ + YOKE_X1 + CHEEK_T + 1.6 + 6.5
    spool = (cyl_x(SP_FL_D, xs_-SP_W/2, xs_-SP_W/2+2, ys_, zs_) + cyl_x(SP_FL_D, xs_+SP_W/2-2, xs_+SP_W/2, ys_, zs_) + cyl_x(SP_BARREL_D, xs_-SP_W/2, xs_+SP_W/2, ys_, zs_)) - cyl_x(SP_BORE, xs_-SP_W/2-1, xs_+SP_W/2+1, ys_, zs_, 48)
    add("spool_supply", spool, "hw", "#ffa94d", "", "28 AWG supply spool (assumed 48x32, bore 10)", SGP)
    add("bolt_spool", cyl_x(8, ax0+5.3, ax1, ys_, zs_), "hw", COL["hw"], "", "M8x70 axle bolt", SGP)
    add("bolthead_spool", cyl_x(13, ax0, ax0+5.3, ys_, zs_, 6), "hw", COL["hw"], "", "axle bolt head", SGP)
    nz = xs_ + YOKE_X1 - SP_NUT - 0.15
    add("nut_adjust", tube_x(14.4, 8.0, nz, nz+SP_NUT, ys_, zs_, 6), "hw", "#fcc419", "", "drag adjuster nut", SGP)
    add("nut_lock", tube_x(14.4, 8.0, xs_+YOKE_X1+CHEEK_T+1.6, ax1, ys_, zs_, 6), "hw", COL["hw"], "", "lock nut", SGP)
    def pulz(cx_, cy_):
        return cyl_z(2*F_R, Z_RUN-F_W/2, Z_RUN+F_W/2, cx_, cy_, 48) - cyl_z(3.0, Z_RUN-3, Z_RUN+3, cx_, cy_, 24)
    add("pul_F1", pulz(*F1), "hw", "#e9ecef", "", "F1 623 V-groove pulley (stationary)", SGP)
    add("so_F1", tube_z_(6.0, 3.2, SHELF["z1"], Z_RUN-F_W/2, F1[0], F1[1]) + cyl_z(3.0, SHELF["z1"], Z_RUN+F_W/2+2.0, *F1, 24) * 0 , "hw", COL["hw"], "", "F1 stand-off tube", SGP) if False else None
    so1 = cyl_z(6.0, SHELF["z1"], Z_RUN-F_W/2, F1[0], F1[1], 24) - cyl_z(3.2, SHELF["z1"]-1, Z_RUN, F1[0], F1[1], 24)
    add("so_F1", so1, "hw", COL["hw"], "", "F1 stand-off tube 14 mm", SGP)
    add("bolt_F1", cyl_z(3.0, SHELF["z1"], Z_RUN+F_W/2, F1[0], F1[1], 24) + cyl_z(5.5, Z_RUN+F_W/2, Z_RUN+F_W/2+2.0, F1[0], F1[1], 24), "hw", COL["hw"], "", "M3x25 F1 bolt", SGP)
    add("pul_F2", pulz(XC+F2_DX, F2_Y), "hw", "#e9ecef", "x", "F2 623 V-groove pulley (on C-frame)", G)
    so2 = cyl_z(6.0, PL_Z1, Z_RUN-F_W/2, XC+F2_DX, F2_Y, 24) - cyl_z(3.2, PL_Z1-1, Z_RUN, XC+F2_DX, F2_Y, 24)
    add("so_F2", so2, "hw", COL["hw"], "x", "F2 stand-off tube 11 mm", G)
    add("bolt_F2", cyl_z(3.0, PL_Z1, Z_RUN+F_W/2, XC+F2_DX, F2_Y, 24) + cyl_z(5.5, Z_RUN+F_W/2, Z_RUN+F_W/2+2.0, XC+F2_DX, F2_Y, 24), "hw", COL["hw"], "x", "M3x20 F2 bolt", G)
    add("pul_F3", cyl_x(2*F_R, XC-F_W/2, XC+F_W/2, F3_Y, F3_Z, 48) - cyl_x(3.0, XC-3, XC+3, F3_Y, F3_Z, 24), "hw", "#e9ecef", "x", "F3 623 V-groove pulley (above the guide)", G)
    add("bolt_F3", cyl_x(3.0, XC-9.5, XC+9.0, F3_Y, F3_Z, 24) + cyl_x(5.5, XC-11.5, XC-9.5, F3_Y, F3_Z, 24), "hw", COL["hw"], "x", "M3x20 F3 axle bolt", G)
''' + s[j:]
s = s.replace('    add("so_F1", tube_z_(6.0', '    pass #')
# wires
i = s.index("    P_top = (YW, G_LEDGE_Z + HEX_H + TH)"); j = s.index('    add("wire_cut"')
s = s[:i] + '''    P_top = (YW, G_LEDGE_Z + HEX_H + TH)
    stat, span, carr = wire_polys(XC)
    add("wire_sup_static", poly3(stat), "wire", COL["wire"], "", "28 AWG supply wire: spool to F1", SGP)
    add("wire_span", poly3(span), "wire", COL["wire"], "span", "28 AWG supply wire: F1 to F2 (stretches with X)", SGP)
    S["wire_span"].bb = np.array([[XW_MIN + F2_DX, Y_RUN - 0.4, Z_RUN - 0.4], [F1[0], Y_RUN + 0.4, Z_RUN + 0.4]])
    add("wire_sup_carr", poly3(carr), "wire", COL["wire"], "x", "28 AWG supply wire: F2, hanger hole, tunnel, F3, plumb drop", G)
''' + s[j:]
s = s.replace("S[\"_meta\"] = dict(P_top=P_top, T1=T1, zt=zt, TK=(TK_Y, TK_Z, TK_R))", "S[\"_meta\"] = dict(P_top=P_top, zt=zt, TK=(TK_Y, TK_Z, TK_R))")
# shifted
rep('''def shifted(it, xw, yt):''', '''def shifted(it, xw, yt):
    if it.grp == "span":
        return poly3(wire_polys(xw)[1])''')
open(P + "scene_rev3.py", "w").write(s)
print("scene patched")
