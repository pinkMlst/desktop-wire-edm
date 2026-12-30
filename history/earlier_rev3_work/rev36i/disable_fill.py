from pathlib import Path
p = Path("project files")
s = p.read_text()
key = "    m += prism_yz(fill, XC - 12.0, XC - 2.4)\n"
print("count", s.count(key))
p.write_text(s.replace(key, "    pass  # fill disabled for inspection\n", 1))
