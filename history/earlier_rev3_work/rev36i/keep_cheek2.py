from pathlib import Path
p = Path("project files")
s = p.read_text()
bad = """    # Keep the pulley cheek continuous across Y 180.5 so the stem is not pinched to a point.
    cheek_keep = box(XC - 12.0, XC - 2.4, 178.5, 186.0, 98.0, 188.0)
    m = m + cheek_keep
"""
print("bad", s.count(bad))
s = s.replace(bad, "", 1)
old = "    zone_plan = box(100.0, 200.0, 180.5, 208.0, 90.0, 190.0)\n    m = (m ^ zone_plan ^ keep_xy) + (m - zone_plan)\n"
new = """    zone_plan = box(100.0, 200.0, 180.5, 208.0, 90.0, 190.0)
    before_plan = m
    m = (m ^ zone_plan ^ keep_xy) + (m - zone_plan)
    # Restore the original pulley cheek across the nose tip so the joint is the cheek width, not a point.
    cheek_zone = box(XC - 12.0, XC - 2.4, 178.8, 188.5, 98.0, 188.0)
    m = m + (before_plan ^ cheek_zone)
"""
print("zone", s.count(old))
if s.count(old) != 1:
    raise SystemExit("zone missing")
p.write_text(s.replace(old, new, 1))
print("ok")
