from pathlib import Path
p = Path("project files")
s = p.read_text()
old = '''        cr = c_nose + (c_rear - c_nose) * t
        # Rev 3.6i: C1 blend from the nose crown (horizontal tangent at Y 192.5) into the straight top ramp.
        y_blend = yc_nose + 28.0
        if y < y_blend:
            slope = (c_rear - c_nose) / (H_Y0 - yc_nose)
            tb = min(max((y - yc_nose) / 28.0, 0.0), 1.0)
            cr = c_nose + slope * 28.0 * (2.0 * tb * tb - tb * tb * tb)
'''
new = '''        # Rev 3.6i fix: one straight top ramp from the rear flange (Y 292, Z 228)
        # forward until it is tangent to the front nose crown. Slope 0.225055.
        cr = 228.0 + 0.22505455123546642 * (y - H_Y0)
'''
print("count", s.count(old))
if s.count(old) != 1:
    raise SystemExit("missing blend")
s = s.replace(old, new, 1)
p.write_text(s)
print("patched crown")
