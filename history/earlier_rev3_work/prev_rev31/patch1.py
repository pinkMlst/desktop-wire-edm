
p='project files'
s=open(p).read()
# 06: constant width +-30
a=s.index('def build_06')
b=s.index('# ================= 07 stationary')
blk=s[a:b].replace('cy - 24, cy + 24','cy - 30, cy + 30')
s=s[:a]+blk+s[b:]
# 07b strap
a=s.index('def build_07b')
b=s.index('def build_07c')
new='''def build_07b():
    """strap clamp, local frame: heel y=0 (jack screw), toe y=24 (rests on part top), bottom z=0"""
    m = box(-6, 6, 0, 24, 0, 6)
    m -= box(-1.7, 1.7, 5.0, 10.0, -1, 7)                     # M3 slot (screw at y=7.5 -> front T-slot row)
    m -= cyl_z(M3T, -1, 7, 0.0, 1.5)                          # M3 heel jack screw (tapped)
    m -= box(-5.0, 5.0, 19.5, 24.0, -1, 0.35)                 # 0.25 mm stainless shim pocket under the toe (+ contact)
    return m

'''
s=s[:a]+new+s[b:]
s=s.replace('("r3_10_worm_takeup_bracket_x1.stl",             build_10, "yfront", 1)','("r3_10_worm_takeup_bracket_x1.stl",             build_10, "yrear", 1)')
open(p,'w').write(s)
