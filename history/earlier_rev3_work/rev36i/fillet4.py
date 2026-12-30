from pathlib import Path
p = Path("project files")
s = p.read_text()
old = "    fill = list(fil_arc) + [(179.95, corner_z + 0.15), (p_line[0] + 0.15, p_line[1] + 0.25)]\n"
print("count", s.count(old))
new = """    # Close along the underside to the corner, then down the cheek rear face, so the polygon does not cross itself.
    if abs(fil_arc[0][0] - 179.813) < 1e-2:
        fill = list(fil_arc) + [(179.813, corner_z)]
    else:
        fill = list(reversed(fil_arc)) + [(179.813, corner_z)]
"""
if s.count(old) != 1:
    raise SystemExit("missing")
p.write_text(s.replace(old, new, 1))
print("ok")
