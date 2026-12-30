
from pathlib import Path
p = Path("project files")
s = p.read_text()

old_cut = '''    m -= prism_yz(corner, XC - 12.2, XC - 2.4)
'''
new_cut = '''    m -= prism_yz(corner, XC - 12.2, XC - 2.4)
    # Fill under the convex arc and above the R 7 pulley circle, forward of Y 175,
    # so the arc continues to the front-top of the circle instead of dropping vertically at Y 175.
    y_step = 175.0
    bez_fwd = [(float(q[0]), float(q[1])) for q in bez if float(q[0]) <= y_step + 1e-6]
    # circle from p3 back to the crown (175, 182)
    a_end = math.atan2(float(p3[1]) - 175.0, float(p3[0]) - 175.0)
    a_crown = math.pi / 2.0
    circ_back = [(175.0 + 7.0 * math.cos(a), 175.0 + 7.0 * math.sin(a)) for a in np.linspace(a_end, a_crown, 24)]
    fill_arc = bez_fwd + circ_back
    m += prism_yz(fill_arc, XC - 12.0, XC - 2.4)
'''
print("cut", s.count(old_cut))
s = s.replace(old_cut, new_cut, 1)

old_zone = '''    # Only the top mating shelf Z 180..188 is clipped to the nose. Stem and nozzle boss stay solid.
    zone_plan = box(100.0, 200.0, 180.5, 208.0, 90.0, 190.0)
    before_plan = m
    m = (m ^ zone_plan ^ keep_xy) + (m - zone_plan)
'''
new_zone = '''    # Nose semicircle trims the top mating shelf and the exposed corners.
    # Do not slice the left pulley cheek root: restore that cheek after the clip.
    zone_plan = box(100.0, 200.0, 180.5, 208.0, 90.0, 190.0)
    before_plan = m
    m = (m ^ zone_plan ^ keep_xy) + (m - zone_plan)
    cheek_root = before_plan ^ box(XC - 12.0, XC - 2.4, 174.0, 186.0, 103.6, 188.0)
    m = m + cheek_root
'''
print("zone", s.count(old_zone))
s = s.replace(old_zone, new_zone, 1)

old_trim = '''    m = m - (left_trim_f ^ front_zone) - (right_trim_f ^ front_zone)
'''
new_trim = '''    # Round only the exposed right front corner. Do not trim the left pulley cheek root.
    m = m - (right_trim_f ^ front_zone)
'''
print("trim", s.count(old_trim))
s = s.replace(old_trim, new_trim, 1)
p.write_text(s)
print("written")
