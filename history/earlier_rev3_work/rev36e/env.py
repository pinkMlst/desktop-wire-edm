import sys; sys.path.insert(0,'project files')
from common import *
from shapely.geometry import Polygon, Point, box as sbox
from shapely.ops import unary_union
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])

def section_polys(mm, y):
    s = mm.section(plane_origin=[0,y,0], plane_normal=[0,1,0])
    if s is None: return []
    p2, T = s.to_2D()
    out=[]
    for pg in p2.polygons_full:
        def back(c):
            c=np.array(c); h=np.c_[c, np.zeros(len(c)), np.ones(len(c))]
            return (T@h.T).T[:, [0,2]]
        ext = back(pg.exterior.coords)
        holes = [back(h.coords) for h in pg.interiors]
        out.append(Polygon(ext, holes).buffer(0))
    return out

# For a set of y, compute outer top of current, and check clearance from slot cavities.
# Identify cavities: holes, plus side notches. Easier: compare section to convex? 
# Use known slot boxes.

slots = []
# nose slots: left x 137.8..146.2? from vertices x 138.05..146.20, y 191.10..196.90, z 192..194.8, bore to 199
for y0,y1 in ((191.10,196.90),(200.10,205.90)):
    slots.append(('noseL', sbox(137.8, 192.0, 146.2, 194.8), y0, y1))
    slots.append(('noseR', sbox(153.8, 192.0, 162.2, 194.8), y0, y1))
# bores vertical: x 141.35..144.65 and 155.35..158.65, y around slot, z up to 199
for y0,y1,yc in ((191.67,195.65,194),(200.67,204.65,203)):
    slots.append(('boreL', sbox(141.35, 192.0, 144.65, 199.0), y0, y1))
    slots.append(('boreR', sbox(155.35, 192.0, 158.65, 199.0), y0, y1))

for y in [191.1, 194, 196, 200, 203, 205.9, 208, 213, 230, 250, 270, 284, 286.2, 287.5, 289, 291.9]:
    ps = section_polys(cur, y)
    mat = unary_union(ps)
    print('Y', y, 'area', round(mat.area,1), 'bounds', np.round(mat.bounds,2), 'n', len(ps))
