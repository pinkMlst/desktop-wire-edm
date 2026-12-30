import sys
sys.path.insert(0,'project files')
from common import *
from shapely.geometry import Polygon, Point, LineString, box as sbox
from shapely.ops import unary_union

def load_any(path, printed):
    m = trimesh.load(path)
    if printed:
        v = m.vertices
        e = np.c_[v[:,0]+126.0, 292.0-v[:,2], v[:,1]+188.0]
        m = trimesh.Trimesh(e, m.faces.copy(), process=False)
        if m.volume < 0: m.invert()
    return m

def sec_y(mm, y):
    s = mm.section(plane_origin=[0,y,0], plane_normal=[0,1,0])
    if s is None: return None
    p2, T = s.to_2D()
    polys=[]
    for pg in p2.polygons_full:
        def back(c):
            c=np.array(c); h=np.c_[c, np.zeros(len(c)), np.ones(len(c))]
            return (T@h.T).T[:, [0,2]]
        polys.append(Polygon(back(pg.exterior.coords), [back(h.coords) for h in pg.interiors]).buffer(0))
    return unary_union(polys)

def sec_z(mm, z):
    s = mm.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
    if s is None: return None
    p2, T = s.to_2D()
    polys=[]
    for pg in p2.polygons_full:
        def back(c):
            c=np.array(c); h=np.c_[c, np.zeros(len(c)), np.ones(len(c))]
            return (T@h.T).T[:, [0,1]]
        polys.append(Polygon(back(pg.exterior.coords), [back(h.coords) for h in pg.interiors]).buffer(0))
    return unary_union(polys)

def sec_x(mm, x):
    s = mm.section(plane_origin=[x,0,0], plane_normal=[1,0,0])
    if s is None: return None
    p2, T = s.to_2D()
    polys=[]
    for pg in p2.polygons_full:
        def back(c):
            c=np.array(c); h=np.c_[c, np.zeros(len(c)), np.ones(len(c))]
            return (T@h.T).T[:, [1,2]]
        polys.append(Polygon(back(pg.exterior.coords), [back(h.coords) for h in pg.interiors]).buffer(0))
    return unary_union(polys)

def min_dist_boundary_to_curve(mat, line):
    return mat.boundary.distance(line)

def report(path, printed=True):
    mm = load_any(path, printed)
    print('==', path, 'vol', round(mm.volume,1))
    # rear slot walls: sections in slot Y range. Measure distance from slot roof/floor/inner end to outer boundary,
    # excluding the open mouth by starting the roof sample 0.0 from mouth? We'll report min distance from roof segments to boundary,
    # but mouth is open so roof near mouth may be close to opening. Use roof from x mouth+0.2? 
    worst = {}
    for y in np.linspace(286.25, 288.95, 7):
        mat = sec_y(mm, float(y))
        if mat is None: continue
        segs = {
          'rear_top_roof': [LineString([(126.4, 220.9),(137.2, 220.9)]), LineString([(162.8, 220.9),(173.6, 220.9)])],
          'rear_mid_roof': [LineString([(126.4, 208.9),(137.2, 208.9)]), LineString([(162.8, 208.9),(173.6, 208.9)])],
          'rear_low_roof': [LineString([(126.4, 196.9),(132.7, 196.9)]), LineString([(167.3, 196.9),(173.6, 196.9)])],
          'rear_top_inner': [LineString([(137.2, 215.1),(137.2, 220.9)]), LineString([(162.8, 215.1),(162.8, 220.9)])],
        }
        for k, ls in segs.items():
            for L in ls:
                d = mat.boundary.distance(L)
                if k not in worst or d < worst[k][0]:
                    worst[k] = (d, round(float(y),2))
    for k,v in worst.items():
        print(f'  {k}: {v[0]:.2f} at Y {v[1]}')

    # nose slots: wall ahead (-Y) from slot front
    worst_ahead = 1e9; where=None
    for z in np.linspace(192.05, 194.75, 6):
        u = sec_z(mm, float(z))
        for y in (194.0, 203.0):
            sf = y - 2.9
            for x in list(np.linspace(138.2, 146.1, 20)) + list(np.linspace(153.9, 161.8, 20)):
                yy = sf - 0.02
                if not u.contains(Point(x, yy)):
                    continue
                while yy > 170 and u.contains(Point(x, yy)):
                    yy -= 0.02
                w = sf - yy
                if w < worst_ahead:
                    worst_ahead = w; where=(round(float(z),2), round(float(x),2), round(y,2))
    print(f'  nose slot ahead: {worst_ahead:.2f} {where}')

    # wall above nose slot roof and bore top
    worst_up = 1e9; where=None
    worst_bore = 1e9; wb=None
    for x in np.linspace(138.3, 161.7, 48):
        mat = sec_x(mm, float(x))
        if mat is None: continue
        for y in (194.0, 203.0):
            for yy in np.linspace(y-2.8, y+2.8, 8):
                p = Point(yy, 194.85)
                if not mat.contains(p):
                    continue
                zz = 194.85
                while zz < 240 and mat.contains(Point(yy, zz)):
                    zz += 0.02
                w = zz - 194.8
                if w < worst_up:
                    worst_up = w; where=(round(float(x),2), round(float(yy),2))
            # bore top: bore is around x=143 or 157, radius 1.65, top 199. Only if this x is within bore
        for xb in (143.0, 157.0):
            if abs(x - xb) <= 1.65:
                for y in (194.0, 203.0):
                    p = Point(y, 199.05)
                    if not mat.contains(p):
                        continue
                    zz = 199.05
                    while zz < 240 and mat.contains(Point(y, zz)):
                        zz += 0.02
                    w = zz - 199.0
                    if w < worst_bore:
                        worst_bore = w; wb=(round(float(x),2), y)
    print(f'  wall above nose slot roof: {worst_up:.2f} {where}')
    print(f'  wall above nose bore top: {worst_bore:.2f} {wb}')

if __name__ == '__main__':
    report('r3_08d_upper_arm_x1.stl', True)
    report('_rev36e/proto2.stl', False)
