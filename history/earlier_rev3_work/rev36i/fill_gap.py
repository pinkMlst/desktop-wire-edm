from pathlib import Path
p = Path("project files")
s = p.read_text()
key = "    m += prism_yz(fill, 143.4, 147.7)\n"
print("count", s.count(key))
add = key + "    # Close the small rectangular gap between the cheek and the stem at Y 179.9..180.0, Z 166.3..166.5.\n    m += box(143.4, 151.2, 179.75, 180.20, 166.20, 166.65)\n"
if s.count(key) != 1:
    raise SystemExit("missing")
p.write_text(s.replace(key, add, 1))
print("ok")
