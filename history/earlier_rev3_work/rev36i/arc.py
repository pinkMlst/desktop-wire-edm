from pathlib import Path
p = Path("project files")
s = p.read_text()
start = s.find("    # Rev 3.6i: one convex curve from the top edge Z 188")
end = s.find("    # Rev 3.6i: concave fillet under the pulley ear")
print(start, end)
if start < 0 or end < 0:
    raise SystemExit("missing")
new = '''    # Rev 3.6i fix: one convex arc from (Y 180.5, Z 188) to the front-top of the R 7 pulley circle.
    # End point at 48 deg from the crown toward the front, tangent to the pulley circle.
    th_end = math.radians(48.0)
    p3 = np.array([175.0 - 7.0 * math.sin(th_end), 175.0 + 7.0 * math.cos(th_end)])
    tang = np.array([-math.cos(th_end), -math.sin(th_end)])  # forward and down
    p0 = np.array([180.5, 188.0])
    p1 = np.array([177.6, 188.0])
    p2 = p3 - tang * 4.2
    ts = np.linspace(0.0, 1.0, 48)
    bez = [((1-t)**3)*p0 + 3*((1-t)**2)*t*p1 + 3*(1-t)*(t**2)*p2 + (t**3)*p3 for t in ts]
    # Cut the corner above the arc, from the start back to the old step, without leaving a shelf.
    corner = [(float(p3[0]), 188.0), (180.5, 188.0)] + [(float(q[0]), float(q[1])) for q in bez[1:]]
    m -= prism_yz(corner, XC - 12.2, XC - 2.4)
    # Remove the old flat shelf between the arc end and the pulley crown if it remains above the circle.
    shelf = [(float(p3[0]), float(p3[1])), (175.0, 182.0), (175.0, 188.0), (float(p3[0]), 188.0)]
    # only cut above the circle and behind the end point, outside the new arc
    m -= prism_yz(shelf, XC - 12.2, XC - 2.4) ^ box(XC - 13.0, XC - 2.0, float(p3[0]), 180.6, float(p3[1]), 188.2)

'''
s = s[:start] + new + s[end:]
p.write_text(s)
print("arc replaced")
