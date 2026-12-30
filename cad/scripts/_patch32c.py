
P = "project files"
b = open(P + "build_rev3.py").read()
a1 = """    fork = box(XC - 10, XC + 10, YW - 2.0, py0 + 0.5, F3_Z - 9.0, ARM_Z0)
    fork -= box(XC - 2.4, XC + 2.4, YW - 3.0, py0 - 0.01, F3_Z - 10.0, ARM_Z0 + 1)   # pulley slot, open to the bottom and front
    fork -= cyl_x(M3, XC - 11, XC + 11, F3_Y, F3_Z)                     # F3 axle"""
a2 = """    fork = box(XC - 10, XC - 2.4, YW - 2.0, py0 + 0.5, F3_Z - 9.0, ARM_Z0)   # single cheek (-X side); F3 is cantilevered on an M3 bolt
    fork -= cyl_x(M3, XC - 11, XC - 2.0, F3_Y, F3_Z)                    # F3 axle"""
assert a1 in b
b = b.replace(a1, a2)
open(P + "build_rev3.py", "w").write(b)
s = open(P + "scene_rev3.py").read()
a1 = '''    add("bolt_F3", cyl_x(3.0, XC-9.5, XC+9.0, F3_Y, F3_Z, 24) + cyl_x(5.5, XC-11.5, XC-9.5, F3_Y, F3_Z, 24), "hw", COL["hw"], "x", "M3x20 F3 axle bolt", G)'''
a2 = '''    add("bolt_F3", cyl_x(3.0, XC-10.0, XC+2.4, F3_Y, F3_Z, 24) + cyl_x(5.5, XC-11.5, XC-10.0, F3_Y, F3_Z, 24), "hw", COL["hw"], "x", "M3x16 F3 axle bolt (cantilever)", G)
    add("nut_F3", tube_x(6.0, 3.0, XC+2.4, XC+4.6, F3_Y, F3_Z, 6), "hw", COL["hw"], "x", "M3 nut (F3)", G)'''
assert a1 in s
s = s.replace(a1, a2)
open(P + "scene_rev3.py", "w").write(s)
