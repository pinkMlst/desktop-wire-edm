P="project files"
s=open(P+"build_rev3.py").read()
def rep(a,b):
    global s
    assert a in s, a
    s=s.replace(a,b)
rep("    m -= flange_pocket_y(10.0, SHAFT_Z, cy - 7, cy - 3)       # Tr8x2 flange scallop with 45 deg roof (was a 22 mm flat bridge)\n","    m -= box(-3.6, 22.5, cy - 24.1, cy - 22.0, 32.9, 39.1)      # Rev 3.3f: front edge trimmed to cy-22 so r3_05b (moved forward) is flush and the brass nut hangs in open air; no flange pocket\n")
rep("    m -= flange_pocket_x(YB, 173.0, XC - 7.0, XC - 3.0)                   # flange scallop with 45 deg roof (was a 24 mm flat bridge)\n","")
rep("    for yy in (YB - 10, YB + 10):\n        m -= cyl_z(M3T, PL_Z1 - 5, PL_Z1 + 1, XC + 9.0, yy)             # tower foot pilots\n","    m -= box(XC + 22.0, XC + 24.1, YB - 16.0, YB + 16.0, 149.4, PL_Z1 + 0.1)   # Rev 3.3f: right edge notched to XC+22 so the flipped r3_08e is flush and the brass nut hangs in open air; no flange pocket\n")
a="    for xx in CRADLE_TIE_X:\n        m -= tear_y(M3T, H_Y1 - 0.01, H_Y1 + 6.0, xx, CRADLE_TIE_Z)\n    return m"
rep(a,"    for xx in CRADLE_TIE_X:\n        m -= tear_y(M3T, H_Y1 - 0.01, H_Y1 + 6.0, xx, CRADLE_TIE_Z)\n    m -= prism_yz([(315.0, PL_Z1 - 1.0), (345.0, PL_Z1 - 1.0), (345.0, 185.8), (330.0, 200.8), (315.0, 185.8)], XC + 17.5, xr1 + 1.0)   # Rev 3.3f: pointed-arch portal (45 deg roof) in the right cheek over the flipped r3_08e (X 166..172, Y 316..344, Z 167..185)\n    return m")
open(P+"build_rev3.py","w").write(s)

t=open(P+"scene_rev3.py").read()
def rep2(a,b):
    global t
    assert a in t, a
    t=t.replace(a,b)
rep2('    add("p05b", B.build_05b(), "print", COL["yfeed"], "y", "r3_05b Y nut tower", G, "r3_05b")\n    add("nutY_flange", tube_y(22, 8.4, cy-6.5, cy-3, xL, SHAFT_Z), "hw", COL["hw"], "y", "Tr8x2 nut flange (Y)", G)\n    add("nutY_body", tube_y(10, 8.4, cy-18, cy-6.5, xL, SHAFT_Z), "hw", COL["hw"], "y", "Tr8x2 nut body (Y)", G)',
'''    add("p05b", B.build_05b().translate([0, -19.0, 0]), "print", COL["yfeed"], "y", "r3_05b Y nut tower (moved forward 19 mm, foot holes on the front MGN12H bolts)", G, "r3_05b")
    # Rev 3.3f: 3-piece brass Tr8x2 spring-loaded anti-backlash nut, hanging in open air in front of the tower wall (wall front face Y = cy-22)
    yf = cy - 22.0
    add("nutY_flange", tube_y(22, 8.4, yf - 3.5, yf, xL, SHAFT_Z), "hw", "#d9a441", "y", "brass Tr8x2 nut flange 22 mm (Y)", G)
    add("nutY_body", tube_y(12.0, 8.4, yf - 14.0, yf - 3.5, xL, SHAFT_Z), "hw", "#c8963a", "y", "brass Tr8x2 main barrel (Y)", G)
    add("nutY_spring", tube_y(14.0, 10.6, yf - 20.0, yf - 14.0, xL, SHAFT_Z), "hw", "#adb5bd", "y", "compression spring 14 mm OD (Y)", G)
    add("nutY_preload", tube_y(15.0, 8.4, yf - 25.0, yf - 20.0, xL, SHAFT_Z), "hw", "#b8862f", "y", "brass preload nut 15 mm OD (Y)", G)''')
rep2('    add("p08e", B.build_08e(), "print", COL["cframe"], "x", "r3_08e X nut tower", G, "r3_08e")',
'    add("p08e", B.build_08e().rotate([0, 0, 180]).translate([2 * XC + 19.0, 2 * YB, 0]), "print", COL["cframe"], "x", "r3_08e X nut tower (flipped 180 deg, foot holes on the right MGN12H bolts)", G, "r3_08e")')
rep2('    add("nutX_flange", tube_x(22, 8.4, XC-6.5, XC-3.0, YB, zs), "hw", COL["hw"], "x", "Tr8x2 nut flange (X)", G)\n    add("nutX_body", tube_x(10, 8.4, XC-18.0, XC-6.5, YB, zs), "hw", COL["hw"], "x", "Tr8x2 nut body (X)", G)',
'''    # Rev 3.3f: 3-piece brass Tr8x2 spring-loaded anti-backlash nut, hanging in open air off the +X face of the tower wall (X = XC+22)
    xf = XC + 22.0
    add("nutX_flange", tube_x(22, 8.4, xf, xf + 3.5, YB, zs), "hw", "#d9a441", "x", "brass Tr8x2 nut flange 22 mm (X)", G)
    add("nutX_body", tube_x(12.0, 8.4, xf + 3.5, xf + 14.0, YB, zs), "hw", "#c8963a", "x", "brass Tr8x2 main barrel (X)", G)
    add("nutX_spring", tube_x(14.0, 10.6, xf + 14.0, xf + 20.0, YB, zs), "hw", "#adb5bd", "x", "compression spring 14 mm OD (X)", G)
    add("nutX_preload", tube_x(15.0, 8.4, xf + 20.0, xf + 25.0, YB, zs), "hw", "#b8862f", "x", "brass preload nut 15 mm OD (X)", G)''')
open(P+"scene_rev3.py","w").write(t)
print("patched")
