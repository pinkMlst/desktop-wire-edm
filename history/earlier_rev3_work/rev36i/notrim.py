from pathlib import Path
p = Path("project files")
s = p.read_text()
old = "    m = m - (left_trim_f ^ front_zone) - (right_trim_f ^ front_zone)\n"
print("count", s.count(old))
p.write_text(s.replace(old, "    pass\n", 1))
