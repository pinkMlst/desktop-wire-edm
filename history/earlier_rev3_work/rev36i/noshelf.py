from pathlib import Path
p = Path("project files")
s = p.read_text()
old = """    # Remove the old flat shelf between the arc end and the pulley crown if it remains above the circle.
    shelf = [(float(p3[0]), float(p3[1])), (175.0, 182.0), (175.0, 188.0), (float(p3[0]), 188.0)]
    # only cut above the circle and behind the end point, outside the new arc
    m -= prism_yz(shelf, XC - 12.2, XC - 2.4) ^ box(XC - 13.0, XC - 2.0, float(p3[0]), 180.6, float(p3[1]), 188.2)
"""
print("count", s.count(old))
p.write_text(s.replace(old, "", 1))
