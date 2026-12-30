from pathlib import Path
p = Path("project files")
s = p.read_text()
old = """    # Restore the original pulley cheek across the nose tip so the joint is the cheek width, not a point.
    cheek_zone = box(XC - 12.0, XC - 2.4, 178.8, 188.5, 98.0, 188.0)
    m = m + (before_plan ^ cheek_zone)
"""
print("restore", s.count(old))
s = s.replace(old, "", 1)
# insert front corner trim before return
key = "    return m\n\ndef build_08f"
print("return", s.count(key))
add = """    # Trim the square front corners so they do not poke past the nose, but leave a solid
    # neck about 6 mm wide at Y 180.5 instead of a tangent-point pinch.
    ys = np.linspace(176.0, 180.5, 18)
    def left_edge(y):
        t = (y - 176.0) / 4.5
        t = min(max(t, 0.0), 1.0)
        # quarter ellipse from X 138 at Y 176 to X 147 at Y 180.5
        return 138.0 + (147.0 - 138.0) * (1.0 - math.sqrt(max(0.0, 1.0 - t * t)))
    def right_edge(y):
        t = (y - 176.0) / 4.5
        t = min(max(t, 0.0), 1.0)
        return 162.0 + (153.0 - 162.0) * (1.0 - math.sqrt(max(0.0, 1.0 - t * t)))
    left_cut = [(120.0, 176.0), (138.0, 176.0)] + [(left_edge(float(y)), float(y)) for y in ys] + [(120.0, 180.5)]
    right_cut = [(162.0, 176.0), (180.0, 176.0), (180.0, 180.5)] + [(right_edge(float(y)), float(y)) for y in ys[::-1]]
    left_trim_f = Manifold.extrude(CrossSection([_ccw(left_cut)]), 100.0).translate([0, 0, 90.0])
    right_trim_f = Manifold.extrude(CrossSection([_ccw(right_cut)]), 100.0).translate([0, 0, 90.0])
    front_zone = box(100.0, 200.0, 176.0, 180.5, 90.0, 190.0)
    m = m - (left_trim_f ^ front_zone) - (right_trim_f ^ front_zone)
    # Close the vertical slit at Y 180.5 on the top shelf with the solid neck.
    m = m + box(147.0, 153.0, 180.15, 181.05, 180.0, 188.0) ^ keep_xy
    return m

def build_08f"""
if s.count(key) != 1:
    raise SystemExit("return missing")
s = s.replace(key, add, 1)
p.write_text(s)
print("patched")
