import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/c08.py').read().split('hexp = reg')[0])
from shapely.geometry import Point
for z,lab in ((97.0,'bore'),(98.8,'bore'),(99.0,'hex'),(100.0,'hex'),(101.4,'hex')):
    ps = c0.slice(z).to_polygons()
    ps = sorted(ps, key=lambda p: -Polygon(p).area)
    outer = Polygon(ps[0]).buffer(0)
    # holes: polygons inside
    holes = [Polygon(p) for p in ps[1:]]
    inner = unary_union(holes) if holes else None
    print('orig z',z,lab,'n polys',len(ps),'outer bounds',np.round(outer.bounds,2).tolist(), 'inner bounds', None if inner is None else np.round(inner.bounds,2).tolist(), 'wall', None if inner is None else round(outer.exterior.distance(inner),3))
for rx,ry in ((10,6),(10,8),(10,4),(12,6)):
    c = nose(c0,rx,ry)
    for z,lab in ((97.0,'bore'),(100.0,'hex'),(101.4,'hex')):
        ps0 = c0.slice(z).to_polygons(); ps0 = sorted(ps0, key=lambda p: -Polygon(p).area)
        inner = unary_union([Polygon(p) for p in ps0[1:]])
        ps = c.slice(z).to_polygons(); ps = sorted(ps, key=lambda p: -Polygon(p).area)
        outer = Polygon(ps[0]).buffer(0)
        print(f'  rx{rx} ry{ry} z{z} {lab} wall {outer.exterior.distance(inner):.3f}')
