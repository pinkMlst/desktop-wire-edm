import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union
import build_rev3 as B
from r3_lib import *

def load(p):
    return trimesh.load(p)

m = B.build_08d()
# use manifold from stl? easier rebuild proto via make
sys.path.insert(0,'project files')
import make
# make already ran and built? it doesn't export manifold. rebuild
k=make.keep_solid()
zone=box(100,200,189.0,293,150,260)
d2=(m ^ zone ^ k) + (m - zone)

def section_y(man, y):
    cs=man.rotate([90,0,0]).slice(y)
    polys=[]
    for p in cs.to_polygons():
        a=np.array(p)
        polys.append(Polygon(np.c_[a[:,0], -a[:,1]]).buffer(0))
    return polys

# rear slots at Y 286.2..289.0. Check sections
print('rear slot sections')
for y in (286.3, 287.5, 288.9):
    polys=section_y(d2, y)
    # material is union
    mat=unary_union(polys)
    print(' Y', y, 'area', round(mat.area,1), 'bounds', np.round(mat.bounds,2))

# distance from slot cavities to outer boundary.
# Reconstruct slot voids by comparing with a solid without? 
# Sample points on slot interior boundaries.
# From earlier section at 287.5:
# top slots Z 215.1..220.9, from side to X 137.2 / 162.8
# mid Z 203.1..208.9
# low Z 191.1..196.9 to 132.7

def min_wall_rear(man):
    worst=1e9; where=None
    for y in np.linspace(286.25, 288.95, 8):
        mat=unary_union(section_y(man, float(y)))
        # slot boundary segments that are internal
        segs=[]
        for z0,z1,xin in ((215.1,220.9,137.2),(203.1,208.9,137.2),(191.1,196.9,132.7)):
            segs += [
                LineString([(126.2,z1),(xin,z1)]), # roof, inset from side opening
                LineString([(126.2,z0),(xin,z0)]), # floor
                LineString([(xin,z0),(xin,z1)]),   # inner end
            ]
            segs += [
                LineString([(300-126.2,z1),(300-xin,z1)]),
                LineString([(300-126.2,z0),(300-xin,z0)]),
                LineString([(300-xin,z0),(300-xin,z1)]),
            ]
        for s in segs:
            # distance to exterior of material
            d=mat.boundary.distance(s)
            # if segment is outside material, skip? slot boundary should be on material boundary
            if d < worst:
                worst=d; where=(round(float(y),2), s.coords[0], s.coords[-1])
    return worst, where

print('rear slot wall proto', min_wall_rear(d2))
print('rear slot wall current', min_wall_rear(m))

# nose slots Z 192..194.8, Y centers 194 and 203, slot y +/- 2.9
def section_z(man, z):
    return unary_union([Polygon(p).buffer(0) for p in man.slice(z).to_polygons()])

def nose_slot_wall(man):
    worst=1e9; where=None
    for z in np.linspace(192.05, 194.75, 6):
        u=section_z(man, float(z))
        for y in B.NH_Y_36:
            sf=y-B.CN_AF/2
            # wall ahead: march -Y from just in front of slot
            for x in list(np.linspace(138.05,146.2,25))+list(np.linspace(153.8,161.95,25)):
                yy=sf-0.02
                if not u.contains(Point(x, yy)): 
                    continue
                while yy>170 and u.contains(Point(x, yy)): yy-=0.02
                w=sf-yy
                if w<worst:
                    worst=w; where=('ahead', round(float(z),2), round(x,2), round(y,2))
            # wall above slot is not in this z slice. check lateral? 
    return worst, where
print('nose slot ahead proto', nose_slot_wall(d2))
print('nose slot ahead current', nose_slot_wall(m))

# wall above nose slots: from slot roof Z 194.8 upward to surface, and from bore top 199
def wall_above_nose(man):
    worst=1e9; where=None
    # vertical sections? use side sections at x across slot
    for x in np.linspace(138.2, 161.8, 40):
        r=man.rotate([0,90,0])
        cs=r.slice(-float(x))
        polys=[]
        for p in cs.to_polygons():
            a=np.array(p)
            polys.append(Polygon(np.c_[a[:,1], a[:,0]]).buffer(0))  # (y,z)
        if not polys: continue
        mat=unary_union(polys)
        for y in B.NH_Y_36:
            # slot roof
            for yy in np.linspace(y-2.9, y+2.9, 7):
                p=Point(yy, 194.8+0.02)
                if not mat.contains(p) and mat.distance(p)>0.05:
                    continue
                # march up
                zz=194.85
                if not mat.contains(Point(yy, zz)):
                    continue
                while zz<240 and mat.contains(Point(yy, zz)): zz+=0.02
                w=zz-194.8
                if w<worst:
                    worst=w; where=(round(float(x),2), round(float(yy),2), 'slot roof')
            # bore top 199, bore radius 1.65 around (x_bore, y)
    return worst, where
print('wall above nose slot roof proto', wall_above_nose(d2))
print('wall above nose slot roof current', wall_above_nose(m))
