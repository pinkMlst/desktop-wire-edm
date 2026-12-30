import sys, numpy as np, trimesh
sys.path.insert(0, 'project files')
from r3_lib import *
from r3_lib import _ccw
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from shapely.geometry import Polygon
from shapely.ops import unary_union

L, W, H = 76.0, 22.0, 8.0
WIDTHS = [5.90, 6.00, 6.10, 6.20, 6.30]
LABELS = ['5.9', '6.0', '6.1', '6.2', '6.3']
SLOT_H = 3.0
SLOT_Z0 = 2.5
SLOT_DEPTH = 11.0
PITCH = 14.5
X0 = 9.0
BORE = 3.3
ENGRAVE = 0.6

def text_polys(s, size, cx, cy):
    tp = TextPath((0, 0), s, size=size, prop=FontProperties(fname='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
    rings = [np.asarray(p) for p in tp.to_polygons() if len(p) >= 3]
    polys = [Polygon(r).buffer(0) for r in rings]
    # even-odd: rings contained in an odd number of others are holes
    out = []
    for i, p in enumerate(polys):
        depth = sum(1 for j, q in enumerate(polys) if j != i and q.contains(p.representative_point()))
        out.append((depth, p))
    solid = None
    for depth, p in sorted(out, key=lambda t: t[0]):
        solid = p if solid is None else (solid.union(p) if depth % 2 == 0 else solid.difference(p))
    minx, miny, maxx, maxy = solid.bounds
    solid = shapely_translate(solid, cx - 0.5*(minx+maxx), cy - 0.5*(miny+maxy))
    return solid

def shapely_translate(g, dx, dy):
    from shapely.affinity import translate
    return translate(g, dx, dy)

def to_cross(g):
    geoms = list(g.geoms) if g.geom_type == 'MultiPolygon' else [g]
    rings = []
    for p in geoms:
        rings.append(_ccw([tuple(c) for c in p.exterior.coords[:-1]]))
        for h in p.interiors:
            rr = [tuple(c) for c in h.coords[:-1]]
            rings.append(rr if _ccw(rr) is not rr else list(reversed(rr)))
    return CrossSection(rings)

def build_coupon():
    m = box(0, L, 0, W, 0, H)
    centers = []
    for i, w in enumerate(WIDTHS):
        xc = X0 + i * PITCH
        centers.append(xc)
        m -= box(xc - w/2, xc + w/2, -0.1, SLOT_DEPTH, SLOT_Z0, SLOT_Z0 + SLOT_H)
        yc = SLOT_DEPTH / 2
        m -= cyl_z(BORE, -0.1, H + 0.1, xc, yc)
        lab = text_polys(LABELS[i], 5.2, xc, 16.6)
        cs = to_cross(lab)
        cut = Manifold.extrude(cs, ENGRAVE + 0.05).translate([0, 0, H - ENGRAVE])
        m -= cut
    return m, centers

if __name__ == '__main__':
    m, centers = build_coupon()
    tm = to_tm(m)
    tm.apply_translation(-tm.bounds[0])
    path = OUT + 'r3_m3_nut_slot_coupon_x1.stl'
    tm.export(path)
    bodies = len(tm.split(only_watertight=False))
    sys.path.insert(0, OUT)
    import build_rev3 as B
    ov = B.check_overhangs(tm)
    print('coupon', path)
    print('extents', np.round(tm.extents, 2).tolist(), 'vol_cm3', round(tm.volume/1000, 3))
    print('watertight', tm.is_watertight, 'winding', tm.is_winding_consistent, 'bodies', bodies, 'overhangs', ov)
    print('slot centers x', centers, 'slot z', SLOT_Z0, SLOT_Z0+SLOT_H, 'depth', SLOT_DEPTH, 'bore', BORE)
    # measure slot widths from a section through slot mid height
    z = SLOT_Z0 + SLOT_H/2
    sec = tm.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    p2, T = sec.to_2D()
    print('section z', z, 'polys', len(p2.polygons_full))
