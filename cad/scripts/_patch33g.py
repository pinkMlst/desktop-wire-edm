P="project files"
s=open(P+"build_rev3.py").read()
def rep(a,b):
    global s
    assert a in s, a
    s=s.replace(a,b,1)

# ---- r3_05: lip pocket + two access channels
rep("    return m\n\ndef build_05b():",
"""    m -= box(-1.6, 21.6, cy - 22.0, cy - 15.99, 34.0, 39.1)          # Rev 3.3g: pocket for the r3_05b lip (wall extended down to Z 34)
    for xx in (10.0 - 5.6569, 10.0 + 5.6569):
        m -= box(xx - 3.2, xx + 3.2, cy - 16.0, cy - 3.5, 36.2, 39.1)  # rear bolt-head / Allen-key channels for the bottom flange bolts, down to Z 36.2
    return m

def build_05b():""")
a=s.index("def build_05b():"); b=s.index("return m",a)+len("return m")
s=s[:a]+'''def build_05b():
    """Y Tr8x2 nut tower, Rev 3.3g (built in its placed position). Wall Y cy-22..cy-16 with a lip down to Z 34, foot behind it (Y cy-16..cy-4).
    The 4 flange bolts come from behind through 3.4 mm clearance holes into the threaded brass flange. Foot = two outer ears (MGN12H bolts at X 0 and 20)
    joined by a top strap above Z 42.4, leaving the middle open as rear access for the bottom bolt heads. Foot top raised to Z 46 so the strap is 3.6 mm thick."""
    cy = CY0
    d45 = 8.0 * math.cos(math.radians(45))
    m = box(-1.5, 21.5, cy - 22, cy - 16, 34.0, 57.0)
    m += box(-3.5, 1.14, cy - 16, cy - 4, 39.0, 46.0) + box(18.86, 23.5, cy - 16, cy - 4, 39.0, 46.0)      # outer ears
    m += box(-3.5, 23.5, cy - 16, cy - 4, 42.4, 46.0)                                                     # top strap over the access gap
    m -= cyl_y(10.4, cy - 23, cy - 3, 10.0, 45.0)
    for sx in (-1, 1):
        for sz in (-1, 1):
            zc = 45.0 + sz * d45
            m -= cyl_y(M3, cy - 23, cy - 15, 10.0 + sx * d45, zc)                                       # clearance holes (vertical in print)
    for xx in (0.0, 20.0):
        m -= cyl_z(M3, 38, 47, xx, cy - 10)
    return m'''+s[b:]

# ---- r3_08: lip pocket + channels
rep("    return m\n\ndef build_08e():",
"""    m -= box(166.0, 172.0, YB - 14.1, YB + 14.1, 162.0, PL_Z1 + 0.1)     # Rev 3.3g: pocket for the r3_08e lip (wall extended down to Z 162)
    for yy in (YB - 5.6569, YB + 5.6569):
        m -= box(153.5, 166.0, yy - 3.2, yy + 3.2, 164.2, PL_Z1 + 0.1)   # rear bolt-head / Allen-key channels for the bottom flange bolts, down to Z 164.2
    return m

def build_08e():""")
a=s.index("def build_08e():"); b=s.index("return m",a)+len("return m")
s=s[:a]+'''def build_08e():
    """X Tr8x2 nut tower, Rev 3.3g, built in its placed position (flipped: wall on +X, foot pointing -X). Wall X 166..172 with a lip down to Z 162,
    foot X 154..166. Same ear + top strap design as r3_05b: outer ears at the MGN12H bolts (Y 320 and 340), strap above Z 170.4, foot top Z 174."""
    d45 = 8.0 * math.cos(math.radians(45))
    m = box(166.0, 172.0, YB - 14, YB + 14, 162.0, 185.0)
    m += box(154.0, 166.0, YB - 14, YB - 8.86, PL_Z1, 174.0) + box(154.0, 166.0, YB + 8.86, YB + 14, PL_Z1, 174.0)   # outer ears
    m += box(154.0, 166.0, YB - 14, YB + 14, 170.4, 174.0)                                                          # top strap
    m -= cyl_x(10.4, 153.0, 173.0, YB, 173.0)
    for sy in (-1, 1):
        for sz in (-1, 1):
            zc = 173.0 + sz * d45
            m -= tear_x(M3, 165.0, 173.0, YB + sy * d45, zc, 0.0, 1.0)                                             # clearance holes, teardrop (print up = +Y)
    for yy in (YB - 10, YB + 10):
        m -= cyl_z(M3, PL_Z1 - 1, 175.0, XC + 10.0, yy)
    return m'''+s[b:]
open(P+"build_rev3.py","w").write(s)

t=open(P+"scene_rev3.py").read()
t=t.replace('B.build_05b().translate([0, -19.0, 0])','B.build_05b()')
t=t.replace('B.build_08e().rotate([0, 0, 180]).translate([2 * XC + 19.0, 2 * YB, 0])','B.build_08e()')
# bolts
a='    add("nutY_preload"'
i=t.index(a); j=t.index("\n",i)+1
t=t[:j]+'''    d45_ = 8.0 * math.cos(math.radians(45))
    for i_, (sx_, sz_) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
        bx_, bz_ = 10.0 + sx_ * d45_, SHAFT_Z + sz_ * d45_
        add("nboltY%d" % i_, cyl_y(3.0, cy - 19.0, cy - 16.0, bx_, bz_) + cyl_y(5.5, cy - 13.0, cy - 16.0, bx_, bz_), "hw", COL["hw"], "y", "M3x10 flange bolt from behind (Y)", G)
'''+t[j:]
a='    add("nutX_preload"'
i=t.index(a); j=t.index("\n",i)+1
t=t[:j]+'''    for i_, (sy_, sz_) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):
        by_, bz_ = YB + sy_ * d45_, 173.0 + sz_ * d45_
        add("nboltX%d" % i_, cyl_x(3.0, 166.0, 169.0, by_, bz_) + cyl_x(5.5, 163.0, 166.0, by_, bz_), "hw", COL["hw"], "x", "M3x10 flange bolt from behind (X)", G)
'''+t[j:]
open(P+"scene_rev3.py","w").write(t)
print("ok")
