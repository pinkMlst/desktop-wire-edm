import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/skirt.py').read().split('d = dome')[0])
import build_rev3 as B
from shapely.geometry import LineString, Point
def slot_wall(m):
    worst=1e9
    for z in (192.1,193.4,194.7):
        U = unary_union([Polygon(p).buffer(0) for p in m.slice(z).to_polygons()])
        for y in NH_Y_36:
            for x in np.linspace(138.0,146.2,40):
                p=Point(x, y-CN_AF/2-0.02)
                if U.contains(p):
                    worst=min(worst, U.boundary.distance(p)+0.02)
            for x in np.linspace(153.8,162.0,40):
                p=Point(x, y-CN_AF/2-0.02)
                if U.contains(p):
                    worst=min(worst, U.boundary.distance(p)+0.02)
    return worst
def bore_wall(m):
    worst=1e9
    for z in (195.5,197,198.8):
        U = unary_union([Polygon(p).buffer(0) for p in m.slice(z).to_polygons()])
        for y in NH_Y_36:
            for xx in (143.0,157.0):
                for a in np.linspace(0,2*np.pi,72):
                    worst=min(worst, U.boundary.distance(Point(xx+1.65*np.cos(a), y+1.65*np.sin(a))))
    return worst
c0area = seat.intersection(reg(d0,188.01)).area
cands=[]
for rx in (12, 13, 14, 16):
  for ry in (7, 8, 9, 10, 11.38):
    for rz in (14, 16, 18, 20):
        cands.append((188.0, rz, ry, rx, 179.5))
res=[]
for (zc,rz,ry,rx,tip) in cands:
    d = dome(d0, zc, rz, ry, rx, tip)
    sw = slot_wall(d); bw=bore_wall(d)
    ca = seat.intersection(reg(d,188.01)).area
    res.append((sw, bw, ca, d0.volume()-d.volume(), zc, rz, ry, rx))
res.sort(key=lambda t: -t[3])
for r in res:
    if True:
        print(f"slotwall {r[0]:.2f} borewall {r[1]:.2f} contact {r[2]:.1f}/{c0area:.1f} removed {r[3]:.0f} zc{r[4]} rz{r[5]} ry{r[6]} rx{r[7]}")
