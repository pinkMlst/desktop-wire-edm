P="project files"
s=open(P+"scene_rev3.py").read()
# wire_polys
a=s.index("def wire_polys(xw):"); b=s.index("def tank_items(")
s=s[:a]+'''def wire_polys(xw, r=None, u=0.0):
    """supply wire: carriage spool (axle on the X carriage, so no stationary leg and no stretching span) -> straight run to F3 -> wrap -> plumb drop.
    r = current spool layer radius (default mid fill), u = axial position of the wire on the spool (+-16 mm)"""
    r = SPOOL["r_mid"] if r is None else r
    b, Ps, Pf = wire_geom(r)
    wrap = arc_pts((F3_Y, F3_Z), F_R, 90 + math.degrees(b), 180, lambda a_, b_: (xw, a_, b_), 8)
    carr = [(xw + u, Ps[0], Ps[1])] + wrap + [(xw, YW, P_TOP_Z)]
    return [], [], carr

'''+s[b:]
# supply items
a=s.index("    # ---- Rev 3.3 stationary wire supply"); b=s.index('    add("pul_F3"')
sup='''    # ---- Rev 3.3e carriage wire supply: spool in a cradle on the X carriage directly above the MGN12H ----
    SGP = "Stationary Wire Supply"
    add("p08f", B.build_08f(), "print", COL["post"], "x", "r3_08f spool cradle (M8 axle at Y 336, Z 218; bolts to saddle plate and hanger)", SGP, "r3_08f")
    zc_, yc_ = SPOOL_ZC, SPOOL_YC
    spool = (cyl_x(SP_FL_D, XC - 16, XC - 14, yc_, zc_, 48) + cyl_x(SP_FL_D, XC + 14, XC + 16, yc_, zc_, 48) + cyl_x(SP_BARREL_D, XC - 16, XC + 16, yc_, zc_, 48)) - cyl_x(SP_BORE, XC - 17, XC + 17, yc_, zc_, 24)
    add("spool_supply", spool, "hw", "#ffa94d", "x", "28 AWG supply spool (assumed 48 mm flange, 32 wide, 24 barrel, bore 10); rides on the carriage", SGP)
    add("bolt_spool", cyl_x(4.0, XC - 26, XC + 30.5, yc_, zc_, 24) + cyl_x(7.5, XC - 29.3, XC - 24, yc_, zc_, 6), "hw", COL["hw"], "x", "M8x60 spool axle bolt (hex head left)", SGP)
    add("nut_adjust", tube_x(14.4, 8.0, XC + 24, XC + 30.5, yc_, zc_, 6), "hw", COL["hw"], "x", "M8 nylon-lock nut (axle, right)", SGP)
    add("felt_spool", tube_x(18.0, 8.4, XC - 18, XC - 16, yc_, zc_, 32) , "hw", "#868e96", "x", "felt drag washer (left)", SGP)
    add("washer_spool", tube_x(18.0, 8.4, XC + 16, XC + 18, yc_, zc_, 32), "hw", "#adb5bd", "x", "M8 plain washer (right)", SGP)
    for i_, (xx_, yy_) in enumerate(CRADLE_SCREWS_):
        add("cscrew_f%d" % i_, cyl_z(1.5, PL_Z1 - 5, PL_Z1 + 6, xx_, yy_, 16) + cyl_z(2.85, PL_Z1 + 6, PL_Z1 + 9, xx_, yy_, 16), "hw", COL["hw"], "x", "M3x14 cradle screw (down into the saddle plate)", SGP)
    for i_, xx_ in enumerate(CRADLE_TIE_X_):
        add("ctie_f%d" % i_, cyl_y(1.5, H_Y0 - 3.0, H_Y1 + 5.0, xx_, CRADLE_TIE_Z_) + cyl_y(2.85, H_Y0 - 5.8, H_Y0 - 3.0, xx_, CRADLE_TIE_Z_), "hw", COL["hw"], "x", "M3x16 cradle tie screw (hanger front into the cradle foot)", SGP)
'''
s=s[:a]+sup+s[b:]
# wires
a=s.index("    stat, span, carr = wire_polys(XC)"); b=s.index('    add("wire_cut"')
s=s[:a]+'''    stat, span, carr = wire_polys(XC)
    add("wire_sup_carr", poly3(carr), "wire", COL["wire"], "x", "28 AWG supply wire: carriage spool, straight run to F3, wrap, plumb drop", SGP)
'''+s[b:]
s=s.replace('''    if it.grp == "span":
        return poly3(wire_polys(xw)[1])
''','')
open(P+"scene_rev3.py","w").write(s)
