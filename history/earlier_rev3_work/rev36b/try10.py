import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/skirt.py').read().split('d = dome')[0])
exec(open('_rev36b/sw.py').read().split('print(\'orig\'')[0].split('from shapely.geometry import LineString')[1].join(['from shapely.geometry import LineString','']))
from shapely.geometry import Point
def wall_ahead(m):
    worst=1e9
    for z in (192.05,193.4,194.75):
        U = unary_union([Polygon(p).buffer(0) for p in m.slice(z).to_polygons()])
        for y in NH_Y_36:
            sf = y - CN_AF/2
            for x in list(np.linspace(138.05,146.2,17))+list(np.linspace(153.8,161.95,17)):
                yy = sf - 0.02
                if not U.contains(Point(x, yy)): continue
                while yy > 170 and U.contains(Point(x, yy)): yy -= 0.02
                worst=min(worst, sf-yy)
    return worst
c0area = seat.intersection(reg(d0,188.01)).area
items=[]
for p in [(188,18,11.38,12,179.5),(188,17.15,9.5,12,179.5),(188,16.92,9.0,12,179.5),(188,17.38,10.0,12,179.5),(188,17.15,9.5,12.5,179.5),(188,18.0,9.5,12,179.5)]:
    m=dome(d0,*p)
    ca = seat.intersection(reg(m,188.01)).area
    print(p, 'slotwall', round(wall_ahead(m),2), 'contact', round(ca,2), 'removed', round(d0.volume()-m.volume(),1))
    items.append((str(p), m))
crop=([0,1,0],[0,212,0])
fig=plt.figure(figsize=(25,5.2*len(items)))
for i,(lab,m) in enumerate(items):
    ax=fig.add_subplot(len(items),5,5*i+1); draw(ax, m, 'top', lab, xlim=(134,166), ylim=(177,200), grid=1)
    ax=fig.add_subplot(len(items),5,5*i+2); draw(ax, m, 'side', 'side', xlim=(177,202), ylim=(186,210), grid=1)
    ax=fig.add_subplot(len(items),5,5*i+3, projection='3d'); iso(ax, [(m,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 32, 22, -125, 'iso', crop=crop)
    ax=fig.add_subplot(len(items),5,5*i+4, projection='3d'); iso(ax, [(m,'#e0b85a')], (150,188,194), 30, 55, -90, 'from above front', crop=crop)
    ax=fig.add_subplot(len(items),5,5*i+5); draw(ax, m, 'front', 'front', xlim=(134,166), ylim=(186,208), grid=1)
plt.tight_layout(); plt.savefig('_rev36b/try10.png', dpi=70)
