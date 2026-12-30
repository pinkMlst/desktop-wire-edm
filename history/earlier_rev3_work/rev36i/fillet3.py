from pathlib import Path
p = Path("project files")
s = p.read_text()
start = s.find("    # Concave fillet R 3 under the pulley ear")
end = s.find("    return m\n", start)
print(start, end)
if start < 0 or end < 0:
    raise SystemExit("missing")
new = '''    # Concave fillet R 2.5 under the pulley ear, tangent to the underside slope
    # and to the cheek rear face Y 179.81. Placed on the cheek that remains after the plan rounding.
    fil_c = (177.313, 164.7392)
    r_f = 2.5
    p_line = (177.9997, 167.1430)
    p_stem = (179.813, 164.7392)
    a0 = math.atan2(p_line[1] - fil_c[1], p_line[0] - fil_c[0])
    a1 = math.atan2(p_stem[1] - fil_c[1], p_stem[0] - fil_c[0])
    arcs = []
    for start_a, end_a in ((a0, a1), (a1, a0)):
        ee = end_a if end_a >= start_a else end_a + 2.0 * math.pi
        arcs.append([(fil_c[0] + r_f * math.cos(a), fil_c[1] + r_f * math.sin(a)) for a in np.linspace(start_a, ee, 28)])
    fil_arc = min(arcs, key=lambda arc: abs(arc[len(arc)//2][0] - 179.0) + abs(arc[len(arc)//2][1] - 166.2))
    m_us = (166.625 - 168.0) / (179.813 - 175.0)
    corner_z = 168.0 + m_us * (179.813 - 175.0)
    # Nudge the closing edges slightly into the solid so the tangent contacts fuse.
    fill = list(fil_arc) + [(179.95, corner_z + 0.15), (p_line[0] + 0.15, p_line[1] + 0.25)]
    m += prism_yz(fill, 143.4, 147.7)
'''
s = s[:start] + new + s[end:]
p.write_text(s)
print("replaced")
