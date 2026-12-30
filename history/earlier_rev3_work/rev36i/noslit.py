from pathlib import Path
p = Path("project files")
s = p.read_text()
old = "    m = m + box(147.0, 153.0, 180.15, 181.05, 180.0, 188.0) ^ keep_xy\n"
print("count", s.count(old))
p.write_text(s.replace(old, "    pass\n", 1))
