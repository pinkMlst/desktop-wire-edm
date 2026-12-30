from pathlib import Path
p = Path("project files")
s = p.read_text()
key = "    m = (dome_front + body_main + body_fl) ^ box(100.0, 200.0, 170.0, H_Y0, ARM_Z0, 235.0)\n"
print("count", s.count(key))
add = key + """
    # Fill the nose crown from the tangent point Y 188.48 to Y 192.5 up to the straight ramp.
    y_tan = 188.47959472863874
    slope_tan = 0.22505455123546642
    def crown_line(y):
        return 228.0 + slope_tan * (y - H_Y0)
    def cap_section(y, n=48):
        dy = yc_nose - y
        half = math.sqrt(max(0.0, 12.0 * 12.0 - dy * dy))
        xl, xr = XC - half, XC + half
        cr = crown_line(y)
        h = h_nose
        zb = ARM_Z0
        th = np.linspace(np.pi, 0.0, n)
        xs = XC + half * np.cos(th)
        zs = h + (cr - h) * np.sin(th)
        pts = [(xl, zb), (xl, h)]
        for x, z in zip(xs, zs):
            pts.append((float(x), float(z)))
        pts += [(xr, h), (xr, zb)]
        out = []
        for pt in pts:
            if not out or abs(pt[0] - out[-1][0]) > 1e-6 or abs(pt[1] - out[-1][1]) > 1e-6:
                out.append(pt)
        return out
    ys_cap = list(np.linspace(y_tan, yc_nose + 0.02, 10))
    slabs_cap = [slab(cap_section(float(y)), float(y)) for y in ys_cap]
    cap = Manifold.batch_boolean([Manifold.batch_hull([a, b]) for a, b in zip(slabs_cap[:-1], slabs_cap[1:])], OpType.Add)
    m = m + cap
"""
if s.count(key) != 1:
    raise SystemExit("missing")
p.write_text(s.replace(key, add, 1))
print("added")
