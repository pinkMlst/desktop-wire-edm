import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from nose import *
from shapely.geometry import Polygon, Point
d0=build_08d()
def dome(m, zc, rz, ry, rx=12.0):
    yc = 179.5 + ry
    ell = ellipsoid((XC, yc, zc), (rx, ry, rz))
    back = box(100.0, 200.0, yc, 320.0, 150.0, 260.0)
    return m ^ (ell + back)
for zc,rz,ry in [(193,13,13.01),(194,12,13.66),(193,13,11.0),(194,13,12.0)]:
    d = dome(d0, zc, rz, ry)
    # bottom contact: compare bottom faces via slice at z=188.01 and projection? Use area of bottom
    # material removed below z=188.05 and y>181.5
    rem = d0 - d
    seat = rem ^ box(139.9,160.1,181.5,207.6,187.9,188.3)
    print(f"zc{zc} rz{rz} ry{ry}: removed {d0.volume()-d.volume():.1f}; seat-zone removed {seat.volume():.3f}")
    # distance from slot voids to outer surface: build slot solids
    for z in (192.1, 193.4, 194.7):
        polys = d.slice(z).to_polygons()
        P = max((Polygon(p) for p in polys), key=lambda p: p.area)
        mind=1e9
        for y in NH_Y_36[:1]:
            for sgn in (-1,1):
                xx = XC + sgn*7.0
                x_in = xx + 3.2 if sgn<0 else xx-3.2
                xs = np.linspace(min(xx, x_in), max(xx,x_in), 5)
                for x in list(xs)+[138.0,162.0]:
                    for yy in (y-CN_AF/2, y, y+CN_AF/2):
                        pt = Point(x,yy)
                        if not P.contains(pt): continue
                        mind=min(mind, P.exterior.distance(pt))
        print("   z",z,"min wall slot->outer", round(mind,2))
    # bore
    for z in (195.5, 198.5):
        polys = d.slice(z).to_polygons()
        P = max((Polygon(p) for p in polys), key=lambda p: p.area)
        md=1e9
        for y in NH_Y_36[:1]:
            for xx in (143.0,157.0):
                for a in np.linspace(0,2*np.pi,48):
                    pt=Point(xx+1.65*np.cos(a), y+1.65*np.sin(a))
                    md=min(md, P.exterior.distance(pt))
        print("   z",z,"min wall bore->outer", round(md,2))
