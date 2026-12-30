from pathlib import Path
p = Path("project files")
s = p.read_text()
key = "    m = m + front_bridge + rear_bridge\n"
print("count", s.count(key))
add = key + """    # Keep the pulley cheek continuous across Y 180.5 so the stem is not pinched to a point.
    cheek_keep = box(XC - 12.0, XC - 2.4, 178.5, 186.0, 98.0, 188.0)
    m = m + cheek_keep
"""
if s.count(key) != 1:
    raise SystemExit("missing")
p.write_text(s.replace(key, add, 1))
print("ok")
