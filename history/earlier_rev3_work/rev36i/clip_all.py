from pathlib import Path
p = Path("project files")
s = p.read_text()
old = "    zone_plan = box(100.0, 200.0, 180.5, 208.0, 180.0, 190.0)\n"
new = "    zone_plan = box(100.0, 200.0, 180.5, 208.0, 90.0, 190.0)\n"
print("count", s.count(old))
p.write_text(s.replace(old, new, 1))
