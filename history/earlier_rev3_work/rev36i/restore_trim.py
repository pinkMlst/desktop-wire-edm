from pathlib import Path
p = Path("project files")
s = p.read_text()
print("pass count", s.count("    pass\n"))
s = s.replace("    pass\n", "    m = m - (left_trim_f ^ front_zone) - (right_trim_f ^ front_zone)\n", 1)
p.write_text(s)
print("restored")
