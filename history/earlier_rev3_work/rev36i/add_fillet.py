from pathlib import Path
p = Path("project files")
s = p.read_text()
old = "    pass  # fill disabled for inspection\n"
print("count", s.count(old))
new = '''    # Concave fillet R 3, centre (177.0, 164.308), tangent to the underside slope and to stem front Y 180.
    fil_c = (177.0, 164.308)
    # tangent to stem
    p_stem = (180.0, 164.308)
    # tangent to underside line z = 168 + m*(y-175)
    m_us = (166.75 - 168.0) / (179.37 - 175.0)
    # foot from center to line
    a_l, b_l, c_l = m_us, -1.0, 168.0 - m_us * 175.0
    denom = a_l * a_l + b_l * b_l
    dist = (a_l * fil_c[0] + b_l * fil_c[1] + c_l) / denom
    p_line = (fil_c[0] - a_l * dist, fil_c[1] - b_l * dist)
    a0 = math.atan2(p_line[1] - fil_c[1], p_line[0] - fil_c[0])
    a1 = math.atan2(p_stem[1] - fil_c[1], p_stem[0] - fil_c[0])
    arcs = []
    for start, end in ((a0, a1), (a1, a0)):
        if end < start:
            end += 2.0 * math.pi
        arcs.append([(fil_c[0] + 3.0 * math.cos(a), fil_c[1] + 3.0 * math.sin(a)) for a in np.linspace(start, end, 24)])
    # keep the arc that stays up in the notch, toward the corner
    fil_arc = max(arcs, key=lambda arc: sum(pt[1] for pt in arc))
    corner_y = 180.0
    corner_z = 168.0 + m_us * (corner_y - 175.0)
    fill = list(fil_arc) + [(corner_y, corner_z), (p_line[0], p_line[1])]
    m += prism_yz(fill, XC - 12.0, XC - 2.4)
'''
if s.count(old) != 1:
    raise SystemExit("missing")
p.write_text(s.replace(old, new, 1))
print("ok")
