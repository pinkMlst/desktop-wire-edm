P="project files"
s=open(P+"build_rev3.py").read()
# r3_05: drop lip pocket, ramp, channels
a=s.index("    m -= box(-1.6, 21.6, cy - 22.0, cy - 15.99, 34.0, 39.1)")
b=s.index("    return m",a)
s=s[:a]+s[b:]
# r3_05b
a=s.index("def build_05b():"); b=s.index("return m",a)+len("return m")
s=s[:a]+'''def build_05b():
    """Y Tr8x2 nut tower, Rev 3.3h (Option A), built in its placed position. Solid L-bracket on Z 39: wall Y cy-22..cy-16 (6 thick), X -3.5..22.3, Z 39..58;
    solid continuous foot Y cy-16..cy-4, Z 39..42 (3 thick). 3 flange clearance holes (Top X 10 Z 53, Left X 2 Z 45, Right X 18 Z 45) take M3 bolts from behind
    into the threaded brass flange. Centre bore dia 9.0 through the wall only. MGN12H bolts at X 0 and 20, Y cy-10."""
    cy = CY0
    m = box(-3.5, 22.3, cy - 22, cy - 16, 39.0, 58.0)
    m += box(-3.5, 22.3, cy - 16, cy - 4, 39.0, 42.0)
    m -= cyl_y(9.0, cy - 23, cy - 15.9, 10.0, 45.0)
    for xx, zz in ((10.0, 53.0), (2.0, 45.0), (18.0, 45.0)):
        m -= cyl_y(M3, cy - 23, cy - 15, xx, zz)
    for xx in (0.0, 20.0):
        m -= cyl_z(M3, 38, 43, xx, cy - 10)
    return m'''+s[b:]
# r3_08: drop lip pocket and channels
a=s.index("    m -= box(166.0, 172.0, YB - 14.1, YB + 14.1, 162.0, PL_Z1 + 0.1)")
b=s.index("    return m",a)
s=s[:a]+s[b:]
a=s.index("def build_08e():"); b=s.index("return m",a)+len("return m")
s=s[:a]+'''def build_08e():
    """X Tr8x2 nut tower, Rev 3.3h (Option A), built in its placed position (flipped: wall on +X, foot pointing -X). Solid L-bracket on Z 167:
    wall X 166..172 (6 thick), Y YB-14..YB+14, Z 167..186; solid continuous foot X 154..166, Z 167..170 (3 thick). 3 flange clearance holes
    (Top Y YB Z 181, Left Y YB-8 Z 173, Right Y YB+8 Z 173), teardrop because they are horizontal in the print orientation. Centre bore dia 9.0 through the wall only."""
    m = box(166.0, 172.0, YB - 14, YB + 14, 167.0, 186.0)
    m += box(154.0, 166.0, YB - 14, YB + 14, 167.0, 170.0)
    m -= cyl_x(9.0, 165.9, 173.0, YB, 173.0)
    for yy, zz in ((YB, 181.0), (YB - 8.0, 173.0), (YB + 8.0, 173.0)):
        m -= tear_x(M3, 165.0, 173.0, yy, zz, 0.0, 1.0)
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(M3, PL_Z1 - 1, 171.0, XC + 10.0, yy)
    return m'''+s[b:]
open(P+"build_rev3.py","w").write(s)

t=open(P+"scene_rev3.py").read()
a='''    for i_, (sx_, sz_) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
        bx_, bz_ = 10.0 + sx_ * d45_, SHAFT_Z + sz_ * d45_'''
assert a in t
t=t.replace(a,'''    for i_, (bx_, bz_) in enumerate(((10.0, 53.0), (2.0, 45.0), (18.0, 45.0))):''')
a='''    for i_, (sy_, sz_) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
        by_, bz_ = YB + sy_ * d45_, 173.0 + sz_ * d45_'''
assert a in t
t=t.replace(a,'''    for i_, (by_, bz_) in enumerate(((YB, 181.0), (YB - 8.0, 173.0), (YB + 8.0, 173.0))):''')
t=t.replace("    d45_ = 8.0 * math.cos(math.radians(45))\n","")
open(P+"scene_rev3.py","w").write(t)
print("ok")
