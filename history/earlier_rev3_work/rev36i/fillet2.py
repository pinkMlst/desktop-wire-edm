from pathlib import Path
p = Path("project files")
s = p.read_text()
old = "    pass  # fillet pending\n"
print("count", s.count(old))
new = '''    # Concave fillet R 3 under the pulley ear, tangent to the underside slope and to stem front Y 180.
    fil_c = (177.0, 164.3076)
    m_us = (166.75 - 168.0) / (179.37 - 175.0)
    a_l, b_l, c_l = m_us, -1.0, 168.0 - m_us * 175.0
    norm = math.hypot(a_l, b_l)
    dist = (a_l * fil_c[0] + b_l * fil_c[1] + c_l) / norm
    p_line = (fil_c[0] - a_l * dist / norm, fil_c[1] - b_l * dist / norm)
    p_stem = (180.0, fil_c[1])
    a0 = math.atan2(p_line[1] - fil_c[1], p_line[0] - fil_c[0])
    a1 = math.atan2(p_stem[1] - fil_c[1], p_stem[0] - fil_c[0])
    arcs = []
    for start, end in ((a0, a1), (a1, a0)):
        ee = end if end >= start else end + 2.0 * math.pi
        arcs.append([(fil_c[0] + 3.0 * math.cos(a), fil_c[1] + 3.0 * math.sin(a)) for a in np.linspace(start, ee, 28)])
    # short arc through the notch, not the long way around the circle
    fil_arc = min(arcs, key=lambda arc: abs(arc[len(arc)//2][0] - 179.0) + abs(arc[len(arc)//2][1] - 166.0))
    corner_z = 168.0 + m_us * (180.0 - 175.0)
    fill = list(fil_arc) + [(180.0, corner_z), (float(p_line[0]), float(p_line[1]))]
    m += prism_yz(fill, XC - 12.0, XC - 2.4)
'''
if s.count(old) != 1:
    raise SystemExit("missing")
p.write_text(s.replace(old, new, 1))
print("ok")
