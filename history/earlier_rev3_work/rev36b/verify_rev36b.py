import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
import numpy as np, trimesh
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
import importlib.util
spec = importlib.util.spec_from_file_location("old_build", "project files")
OB = importlib.util.module_from_spec(spec); spec.loader.exec_module(OB)

d0, c0 = OB.build_08d(), OB.build_08c()
d1, c1 = B.build_08d(), B.build_08c()
print("=== material only removed ===")
for n,a,b in (("r3_08d",d0,d1),("r3_08c",c0,c1)):
    print(f"  {n}: vol {a.volume():.1f} -> {b.volume():.1f} mm3 ({(b.volume()-a.volume())/a.volume()*100:+.2f}%), added {(b-a).volume():.4f}, removed {(a-b).volume():.1f}")
    print(f"     eng bounds {np.round(b.bounding_box(),2)}")
# 08c changes confined to boss
up = box(100,200,150,320,101.5,200)
print("  r3_08c change above Z 101.5 (should be 0):", round(((c0-c1)+(c1-c0)).volume() - (((c0-c1)+(c1-c0)) ^ box(100,200,150,320,90,101.5)).volume(),4))

print("=== STL checks (print orientation) ===")
for f, orient, fn in (("r3_08c_upper_nozzle_holder_x1.stl","xface",B.build_08c),("r3_08d_upper_arm_x1.stl","yrear",B.build_08d)):
    tm = trimesh.load(f)
    tb,_ = B._orient(to_tm(fn()), orient)
    print(f"  {f}: wt {tm.is_watertight} winding {tm.is_winding_consistent} bodies {len(tm.split(only_watertight=False))} extents {np.round(tm.extents,2).tolist()} vol {tm.volume:.1f} overhangs {B.check_overhangs(tm)} orient {orient}")
    # fine overhang
    nz = tm.face_normals[:,2]; zc = tm.triangles_center[:,2]
    steep = (nz < -0.715) & (zc > 0.15)
    area = tm.area_faces[steep].sum()
    print(f"     steep downward face area above bed: {area:.3f} mm2")

print("=== walls ===")
def U(m,z): return unary_union([Polygon(p).buffer(0) for p in m.slice(z).to_polygons()])
def slot_wall(m):
    worst=1e9
    for z in (192.05,193.4,194.75):
        u = U(m,z)
        for y in B.NH_Y_36:
            sf = y - B.CN_AF/2
            for x in list(np.linspace(138.05,146.2,33))+list(np.linspace(153.8,161.95,33)):
                yy = sf - 0.02
                if not u.contains(Point(x, yy)): continue
                while yy > 170 and u.contains(Point(x, yy)): yy -= 0.02
                worst=min(worst, sf-yy)
    return worst
def bore_wall(m):
    worst=1e9
    for z in (195.2,196.5,198.0,198.9):
        u = U(m,z)
        for y in B.NH_Y_36:
            for xx in (143.0,157.0):
                for a in np.linspace(0,2*np.pi,72):
                    worst=min(worst, u.boundary.distance(Point(xx+1.65*np.cos(a), y+1.65*np.sin(a))))
    return worst
for n,m in (("orig",d0),("3.6b",d1)):
    print(f"  r3_08d {n}: min wall ahead of 4 nozzle-holder captive-nut slots {slot_wall(m):.2f} mm; min wall around 3.3 mm bolt bores {bore_wall(m):.2f} mm")
def inner_wall(m, z):
    ps = sorted(m.slice(z).to_polygons(), key=lambda p: -Polygon(p).area)
    outer = Polygon(ps[0]).buffer(0)
    inner = unary_union([Polygon(p) for p in ps[1:]])
    return outer.exterior.distance(inner)
for n,m in (("orig",c0),("3.6b",c1)):
    print(f"  r3_08c {n}: bore wall (z97) {inner_wall(m,97.0):.3f} mm; hex pocket wall (z100) {inner_wall(m,100.0):.3f} mm; top z101.4 {inner_wall(m,101.4):.3f} mm")
# top flat around hex: area of top face of boss outside hex
def top_area(m):
    u = U(m, 101.45)
    return u.area
print(f"  r3_08c top face area at Z 101.45: orig {top_area(c0):.1f}, 3.6b {top_area(c1):.1f}; bottom face Z 95.95: orig {U(c0,95.95).area:.1f}, 3.6b {U(c1,95.95).area:.1f}")
# clamping flat radial width at front: from hex front to outer front at x=150
for n,m in (("orig",c0),("3.6b",c1)):
    u = U(m,100.0)
    print(f"  r3_08c {n}: top outline front Y at X=150: {u.intersection(__import__('shapely').geometry.LineString([(150,150),(150,200)])).bounds[1]:.2f}")

seat = U(c0,187.99)
b0 = seat.intersection(U(d0,188.01)).area; b1 = seat.intersection(U(d1,188.01)).area
print(f"=== r3_08c/r3_08d seating contact area: orig {b0:.2f} mm2, 3.6b {b1:.2f} mm2 ({b1-b0:+.2f}) ===")
# bottom flatness: bottom face z
print("  r3_08d bottom z min:", round(d1.bounding_box()[2],3))

print("=== scene collisions ===")
S = sc.build("plate")
alln = [n for n in S if not n.startswith("_")]
print("scene items:", len(alln))
bad=0; pairs=0
for i,a in enumerate(alln):
    for b in alln[i+1:]:
        if frozenset((a,b)) in sc.MATED: continue
        ba, bb = S[a].bb, S[b].bb
        if (ba[1] < bb[0]).any() or (bb[1] < ba[0]).any(): continue
        pairs+=1
        v = (S[a].man ^ S[b].man).volume()
        if v > 0.01:
            bad+=1; print("  COLLISION", a, b, round(v,3))
print(f"  checked {pairs} overlapping-bbox pairs, collisions {bad}")
