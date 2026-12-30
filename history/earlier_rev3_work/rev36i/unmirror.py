from pathlib import Path
p = Path("project files")
s = p.read_text()
old = """    # Mirror the R 12 nose across the tip Y 180.5 so the front upper body rounds into the nose
    # and the square corners at Y 180.5, X 138 and X 162 no longer poke past the blue nose.
    front_circ = sg2.Point(XC, 2.0 * 180.5 - yc_n).buffer(12.0, resolution=64)
    front_keep = Manifold.extrude(CrossSection([_ccw(list(front_circ.exterior.coords)[:-1])]), 120.0).translate([0, 0, 80.0])
    zone_front = box(100.0, 200.0, 160.0, 180.5, 90.0, 190.0)
    m = (m ^ zone_front ^ front_keep) + (m - zone_front)
"""
print("mirror", s.count(old))
s = s.replace(old, "", 1)
old = """    # Keep the lower stem joined through the nose tip without a zero-width pinch.
    # Neck stays below Z 166 so it does not enter the F3 pulley (pulley Z 170..180).
    neck = box(149.1, 150.9, 179.7, 181.3, 97.5, 166.2)
    m = m + neck
"""
print("neck", s.count(old))
s = s.replace(old, "", 1)
old = "    zone_plan = box(100.0, 200.0, 180.5, 208.0, 90.0, 190.0)\n"
new = "    # Only the top mating shelf Z 180..188 is clipped to the nose. Stem and nozzle boss stay solid.\n    zone_plan = box(100.0, 200.0, 180.5, 208.0, 180.0, 190.0)\n"
print("zone", s.count(old))
s = s.replace(old, new, 1)
p.write_text(s)
print("done")
