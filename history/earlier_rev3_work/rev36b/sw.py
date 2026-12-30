import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/skirt.py').read().split('d = dome')[0])
from shapely.geometry import LineString
def slot_wall(m):
    worst=1e9; where=None
    for z in (192.05,193.4,194.75):
        U = unary_union([Polygon(p).buffer(0) for p in m.slice(z).to_polygons()])
        for y in NH_Y_36:
            sf = y - CN_AF/2
            for x in np.linspace(138.0,146.2,42):
                inter = U.intersection(LineString([(x, sf-0.05),(x, sf+0.05)]))
                if inter.is_empty: continue
                # material just in front of slot front wall: go down in y from sf
                col = U.intersection(LineString([(x, 160.0),(x, sf-0.01)]))
                if col.is_empty: w=0.0
                else:
                    segs=[col] if col.geom_type=='LineString' else [g for g in getattr(col,'geoms',[]) if g.geom_type=='LineString']
                    if not segs: w=0.0; 
                    else: seg = max(segs, key=lambda s: s.bounds[3])
                    w = sf - seg.bounds[1] if abs(seg.bounds[3]-(sf-0.01))<0.02 else 0.0
                if w<worst: worst=w; where=(round(x,2), round(y,1), z)
            for x in np.linspace(153.8,162.0,42):
                col = U.intersection(LineString([(x, 160.0),(x, sf-0.01)]))
                if col.is_empty: w=0.0
                else:
                    segs=[col] if col.geom_type=='LineString' else [g for g in getattr(col,'geoms',[]) if g.geom_type=='LineString']
                    if not segs: w=0.0; 
                    else: seg = max(segs, key=lambda s: s.bounds[3])
                    w = sf - seg.bounds[1] if abs(seg.bounds[3]-(sf-0.01))<0.02 else 0.0
                if w<worst: worst=w; where=(round(x,2), round(y,1), z)
    return worst, where
print('orig', slot_wall(d0))
for p in [(188,18,11.38,12,179.5),(188,16,7.08,12,179.5),(188,18,9,12,179.5),(188,18,8,13,179.5),(188,20,9,14,179.5)]:
    d=dome(d0,*p); print(p, slot_wall(d), 'removed', round(d0.volume()-d.volume(),1))
