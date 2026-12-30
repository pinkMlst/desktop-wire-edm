import re
P="project files"
s=open(P+"build_rev3.py").read()
# ---------- build_08 ----------
a=s.index("def build_08():"); b=s.index("def build_08e():")
new08='''HANGER_ROWS = ((16.0, 206.0), (16.0, 218.0), (20.5, 194.0))   # upper-arm flange bolt pattern (|dx| from XC, Z); the 194 row sits outside the wire fan
CRADLE_SCREWS = ((XC - 13.0, 308.5), (XC + 13.0, 308.5))             # vertical M3 into the saddle plate (cradle front tabs)
CRADLE_TIE_X = (XC - 21.0, XC + 21.0)                                 # horizontal M3 from the hanger front into the cradle feet
CRADLE_TIE_Z = 170.0
def build_08():
    x0, x1 = XC - 24, XC + 24
    m = box(x0, x1, H_Y0, YB + 19, PL_Z0, PL_Z1)                       # saddle plate over the MGN12H block
    m += box(x0, x1, YB - 19, YB - 14, 149.5, PL_Z0) + box(XC - 16, XC + 16, YB + 14, YB + 19, 149.5, PL_Z0)  # wrap-around skirts (0.5 mm from block)
    m += box(x0, x1, H_Y0, H_Y1, H_Z0, H_Z1)                            # hanger plate (J-arm + upper arm bolt to its front)
    m += box(x0, x1, H_Y1 - 0.01, YB - 14, 149.5, PL_Z0 + 0.01)         # Rev 3.3e: solid saddle-to-hanger block (replaces the 45 deg gusset and its V notch)
    for xx in (XC - 10, XC + 10):
        for yy in (YB - 10, YB + 10):
            m -= cyl_z(M3, PL_Z0 - 1, PL_Z1 + 1, xx, yy)
    m -= flange_pocket_x(YB, 173.0, XC - 7.0, XC - 3.0)                   # flange scallop with 45 deg roof (was a 24 mm flat bridge)
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(M3T, PL_Z1 - 5, PL_Z1 + 1, XC + 9.0, yy)             # tower foot pilots
    for z in (126.0, 146.0):
        m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, XC, z)                     # J-arm flange pilots
    m -= wire_fan(True)                                                  # Rev 3.3e: flared wire window for every spool fill level and axial position
    for dx, z in HANGER_ROWS:
        for xx in (XC - dx, XC + dx):
            m -= cyl_y(M3T, H_Y0 - 1, H_Y0 + 10, xx, z)                 # upper arm flange pilots
    for xx, yy in CRADLE_SCREWS:
        m -= tear_z(M3T, PL_Z1 - 5, PL_Z1 + 1, xx, yy)                  # spool cradle screws (heat-set / self-tap), teardrop (X is print-up)
    for xx in CRADLE_TIE_X:
        m -= tear_y(M3, H_Y0 - 1, H_Y1 + 1, xx, CRADLE_TIE_Z)           # cradle tie screws pass through the hanger plate
    return m

'''
s=s[:a]+new08+s[b:]
# ---------- build_08d ----------
a=s.index("def build_08d():"); b=s.index("def nozzle_boss(")
new08d='''TK_BOLTS = ((XC - 21.0, H_Y0 - 4.0), (XC - 16.0, H_Y0 - 4.0))      # take-up bracket screws (from the top of the arm into inserts in r3_10), left of the wire fan
def build_08d():
    """upper arm (Rev 3.3e: widened to 40 mm behind Y 205 so the underside wire channel leaves 8 mm side walls; bolts to the hanger plate front; prints upside down)"""
    c = XC
    poly = [(c - 12, ARM_Y0), (c + 12, ARM_Y0), (c + 12, 205.0), (c + 20, 213.0), (c + 20, H_Y0 - 8), (c + 24, H_Y0 - 8), (c + 24, H_Y0), (c - 24, H_Y0), (c - 24, H_Y0 - 8), (c - 20, H_Y0 - 8), (c - 20, 213.0), (c - 12, 205.0)]
    m = Manifold.extrude(CrossSection([_ccw(poly)]), ARM_Z1 - ARM_Z0).translate([0, 0, ARM_Z0])
    for dx, z in HANGER_ROWS:
        for xx in (XC - dx, XC + dx):
            m -= cyl_y(M3, H_Y0 - 9, H_Y0 + 1, xx, z)
    for y in NH_Y:
        for xx in (XC - 7.0, XC + 7.0):
            m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, xx, y)              # nozzle holder pilots (moved off the wire fan)
    for xx, yy in TK_BOLTS:
        m -= cyl_z(M3, ARM_Z0 - 1, ARM_Z1 + 1, xx, yy)                  # take-up bracket screws from the top
    m -= wire_fan(False)                                                  # underside channel for the supply wire
    return m

'''
s=s[:a]+new08d+s[b:]
# ---------- build_08c ----------
old="""    for y in NH_Y:
        m -= cyl_z(M3, ARM_Z0 - 9, ARM_Z0 + 1, XC, y)
    return m"""
assert old in s
s=s.replace(old,"""    for y in NH_Y:
        for xx in (XC - 7.0, XC + 7.0):
            m -= cyl_z(M3, ARM_Z0 - 9, ARM_Z0 + 1, xx, y)
    m -= wire_fan(True)                                                  # Rev 3.3e: wire arrives from the carriage spool, flared passage through the top plate and stem
    return m""")
# ---------- build_09 ----------
old="""    ribs = box(xl(-10), xl(-5.0), STEM_Y0 - 4, STEM_Y0, 20, 104) + box(xl(5.0), xl(10), STEM_Y0 - 4, STEM_Y0, 28, 104)   # Rev 3: edge ribs 5 wide (were 2.5)"""
assert old in s
s=s.replace(old,"""    ribs = box(xl(-10), xl(-5.0), STEM_Y0 - 4, STEM_Y0, 20, ARCH_Z1) + box(xl(5.0), xl(10), STEM_Y0 - 4, STEM_Y0, 28, ARCH_Z1)   # Rev 3.3e: edge ribs run up to the top of the arch (no 104..106 neck)""")
old="    m = plate + rib + rail + stem + ribs + arch + flange + fair\n"
assert old in s
s=s.replace(old,"""    m = plate + rib + rail + stem + ribs + arch + flange + fair
    CH = 2.4                                                              # Rev 3.3e: 45 deg fillet-chamfer where the arch underside meets the stem rear face (0.8 mm above the v4 rim top Z 102.8 at its lowest point)
    m += prism_yz([(STEM_Y1 - 0.01, ARCH_Z0 + 0.01), (STEM_Y1 + CH, ARCH_Z0 + 0.01), (STEM_Y1 - 0.01, ARCH_Z0 - CH)], xl(-10), xl(10))
""")
# ---------- build_10 ----------
a=s.index("def build_10():"); b=s.index("def build_15():")
new10='''TK_BOLT_PTS = ((XC - 21.0, H_Y0 - 4.0), (XC - 16.0, H_Y0 - 4.0))
def build_10():
    """Worm gearmotor take-up bracket (Rev 3.3e rib upgrade): 6 mm motor plate (front face Y 285.2 unchanged, rear face Y 291.2) + 6 mm top flange under r3_08d (X 94..137, out of the wire fan)
    + three triangular gusset ribs on the front corner tying the motor face into the flange. Prints Y-rear face down, support-free (every rib narrows as it rises)."""
    yy0 = Y_RET - 2.2
    y_face = yy0 + 6.2; y_back = y_face + 6.0
    m = box(XC - 56, XC - 13, yy0, y_back, 182.0, 188.0)
    m += box(XC - 56, XC - 12, y_face, y_back, 128.0, 188.0)
    for xa in (XC - 56, XC - 36.5, XC - 17):                       # ribs 5 mm wide (X 94..99, 113.5..118.5, 133..138)
        m += prism_yz([(yy0, 182.01), (y_face + 0.01, 182.01), (y_face + 0.01, 171.0)], xa, xa + 5.0)
    for xx, yy in TK_BOLT_PTS:
        m -= tear_z(M3T, 182.0, 188.5, xx, yy, 0.0, -1.0)           # insert pilots from the top (screws come down through r3_08d)
    for dx in (-15.5, 15.5):
        for dz in (-15.5, 15.5):
            m -= cyl_y(M3, y_face - 1.0, y_back + 1.0, XC - 34.0 + dx, TK_Z + dz)
    m -= cyl_y(12.0, y_face - 1.0, y_back + 1.0, XC - 34.0, TK_Z)
    return m

'''
s=s[:a]+new10+s[b:]
# ---------- remove build_17, add build_08f ----------
a=s.index("def build_17():")
b=s.index("\n\n", s.index("return m", a))+2
s=s[:a]+s[b:]
new08f='''def build_08f():
    """Carriage spool cradle (Rev 3.3e): two web posts with M8 axle boss at (Y 336, Z 218), feet bolted to the saddle plate (2 M3 down) and to the hanger plate (2 M3 from the front), rear tie bar. Prints flat, no supports."""
    import shapely.geometry as sg
    yc, zc = SPOOL_YC, SPOOL_ZC
    foot = sg.Polygon([(H_Y1, PL_Z1), (352.0, PL_Z1), (352.0, PL_Z1 + 6.0), (H_Y1, PL_Z1 + 6.0)])
    web = sg.Point(yc, zc).buffer(13.5, 48).union(foot).convex_hull
    web_pts = list(web.exterior.coords)[:-1]
    xl0, xr1 = XC - 24, XC + 24
    m = prism_yz(web_pts, xl0, xl0 + 6.0) + prism_yz(web_pts, xr1 - 6.0, xr1)
    m += box(xl0, XC - 9.0, H_Y1, H_Y1 + 13.0, PL_Z1, PL_Z1 + 6.0) + box(XC + 9.0, xr1, H_Y1, H_Y1 + 13.0, PL_Z1, PL_Z1 + 6.0)   # front tabs (screws down into the saddle)
    m += box(xl0, xr1, 346.0, 352.0, PL_Z1, PL_Z1 + 8.0)                                                                     # rear tie bar
    m -= tear_x(M8, xl0 - 1, xr1 + 1, yc, zc, 0.0, 1.0)
    for xx, yy in CRADLE_SCREWS:
        m -= cyl_z(M3, PL_Z1 - 1, PL_Z1 + 7, xx, yy)
    for xx in CRADLE_TIE_X:
        m -= tear_y(M3T, H_Y1 - 0.01, H_Y1 + 6.0, xx, CRADLE_TIE_Z)
    return m

'''
s=s.replace("def build_09b():",new08f+"def build_09b():",1) if False else s
i=s.index("# ================= 09 lower under-pass arm")
s=s[:i]+new08f+s[i:]
s=s.replace('    ("r3_17_fairlead_bridge_x1.stl",                build_17, "xface", 1),\n','    ("r3_08f_spool_cradle_x1.stl",                  build_08f, "flat", 1),\n')
s=s.replace('    ("r3_17b_spool_riser_x1.stl",                   R33.build_17b, "auto", 1),\n','')
s=s.replace('    ("r3_17c_spool_wedge_washer_x1.stl",            R33.build_17c, "axle_up", 1),\n','')
s=re.sub(r"ROT\['axle_up'\][^\n]*\n","",s)
s=s.replace("from r3_lib import *","from r3_lib import *\nfrom r3_lib import _ccw",1) if "from r3_lib import _ccw" not in s else s
open(P+"build_rev3.py","w").write(s)
# ---------- rev33_parts: drop riser/wedge ----------
p=P+"rev33_parts.py"; s=open(p).read()
a=s.index("def build_17b():")
s=s[:a].rstrip()+"\n"
open(p,"w").write(s)
