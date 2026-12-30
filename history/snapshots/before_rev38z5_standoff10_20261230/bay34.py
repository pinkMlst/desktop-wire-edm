import sys; sys.path.insert(0,"project files")
import rev33_parts as R
from r3_lib import *
from r3_lib import _ccw
# bay outer X -80..-51.3, Y 351.2..432.8
BX0, BX1 = -80.0, -51.3
BY0, BY1 = 351.2, 432.8
IX0, IX1 = -77.2, -51.3     # cavity X (outer wall 2.8)
PX = -64.5
PY = (372.0, 396.0)        # 24 mm apart
PAD_TOP = 1.0
def label(text, cx, cy, size=4.0, h=0.6, z0=PAD_TOP - 0.05):
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = tp.to_polygons()
    from shapely.geometry import Polygon
    acc = None
    for pp in polys:
        if len(pp) < 3: continue
        g = Polygon(pp).buffer(0)
        acc = g if acc is None else acc.symmetric_difference(g)
    regs = list(acc.geoms) if hasattr(acc, "geoms") else [acc]
    cont = []
    for g in regs:
        cont.append(_ccw([tuple(p) for p in g.exterior.coords]))
        for hh in g.interiors:
            hp = [tuple(p) for p in hh.coords]
            cont.append(hp if _ccw(hp) != hp else hp[::-1])
    cs = CrossSection(cont)
    ext = cs.bounds()
    cs = cs.translate([cx - (ext[0] + ext[2]) / 2, cy - (ext[1] + ext[3]) / 2])
    return Manifold.extrude(cs, h).translate([0, 0, z0])

def bay_base(m):
    # outer shell
    shell_ = box(BX0, -48.5, BY0, BY1, -5.0, 38.0)
    shell_ -= box(IX0, -48.5, BY0 + 2.8, BY1 - 2.8, -2.6, 39.0)
    m = m + shell_
    # remove old left lugs and add new ones
    for (lx, ly) in ((-53.3, 355.2), (-53.3, 428.8)):
        m -= cyl_z(8.2, -6.0, 39.0, lx, ly)
    for (lx, ly) in ((-76.0, 355.2), (-76.0, 428.8)):
        m += cyl_z(8.0, -5.0, 38.0, lx, ly)
        m -= cyl_z(4.5, -6.0, 4.0, lx, ly, 32)
        m -= Manifold.cylinder(2.25, 2.25, 0.0, 32).translate([lx, ly, 4.0])
    # pads
    for py in PY:
        m += cyl_z(16.0, -2.7, PAD_TOP, PX, py)
        m -= cyl_z(3.3, -6.0, PAD_TOP + 1, PX, py, 32)
        # hex nut trap from bottom: AF 5.7, depth 2.6 -> roof at Z -2.4, insulated
        m -= hexprism_z(5.7, -5.1, -2.4, PX, py)
    # divider full height between posts
    m += box(IX0, -51.3, 383.0, 385.0, PAD_TOP - 0.1, 35.2)
    # USB window through new outer wall, aligned with existing -X window (Y 409.8 +- 7.3)
    pts = []
    for x in (BX0 - 0.5, IX0 + 0.5):
        for (dy, z) in [(-7.3, 6.5), (7.3, 6.5), (7.3, 16.0), (0.0, 23.3), (-7.3, 16.0)]: pts.append((x, 409.8 + dy, z))
    m -= Manifold.hull_points(pts)
    m += label("+12V", PX, 365.6, size=3.2)
    m += label("GND", PX, 402.4, size=3.2)
    # cable entry slot for 12V leads in outer wall front? skip
    return m
def bay_lid(m):
    m = m + box(BX0 - 3.0, -51.3, BY0 - 3.0, BY1 + 3.0, 38.0, 41.0)
    # skirt outside the bay walls
    sk = box(BX0 - 3.0, -51.3, BY0 - 3.0, BY1 + 3.0, 32.0, 38.0) - box(BX0 - 0.4, -48.0, BY0 - 0.4, BY1 + 0.4, 31.0, 38.1)
    m = m + sk
    for (lx, ly) in ((-53.3, 355.2), (-53.3, 428.8)):
        m -= cyl_z(8.6, 27.0, 42.0, lx, ly)
    # old left skirt segment now lies inside the bay: remove it
    m -= box(-55.0, -51.3, 353.0, 431.0, 31.0, 38.0)
    for (lx, ly) in ((-76.0, 355.2), (-76.0, 428.8)):
        m += cyl_z(8.0, 38.0, 41.0, lx, ly)
        m -= cyl_z(3.4, 27.0, 42.0, lx, ly, 32)
    return m
