
p = "project files"
s = open(p).read()
old = """    for dy in (-20.0, 20.0):
        m -= cyl_x(M8_06, 311 + o, 349 + o, cy + dy, AX_Z_06)
"""
new = """    #  () Option 1: front bore (dy -20) round dia 8.35; rear bore (dy +20) 1.0 mm vertical stadium slot,
    # 8.35 wide in Y x 9.35 tall in Z (cylinders at Z 29.38 / 30.38), so the rear axle can float vertically while the front locates it
    m -= cyl_x(M8_06, 311 + o, 349 + o, cy - 20.0, AX_Z_06)
    yr = cy + 20.0
    m -= cyl_x(M8_06, 311 + o, 349 + o, yr, AX_Z_06 - 0.5)
    m -= cyl_x(M8_06, 311 + o, 349 + o, yr, AX_Z_06 + 0.5)
    m -= box(311 + o, 349 + o, yr - M8_06 / 2, yr + M8_06 / 2, AX_Z_06 - 0.5, AX_Z_06 + 0.5)
"""
assert s.count(old) == 1
s = s.replace(old, new)
open(p, "w").write(s)
print("ok")
