import sys, numpy as np, trimesh
R='project files'
sys.path.insert(0,R)
import build_rev3 as B
from r3_lib import *
def rings(m, axis, v):
    n=[0,0,0]; n[axis]=1; o=[0,0,0]; o[axis]=v
    sec = m.section(plane_origin=o, plane_normal=n)
    out=[]
    if sec is None: return out
    p2,T = sec.to_2D()
    for poly in p2.polygons_full:
        for ring in poly.interiors:
            c=np.array(ring.centroid.coords[0]); b=ring.bounds
            w3=T @ np.array([c[0],c[1],0,1.0])
            out.append((tuple(float(x) for x in np.round(w3[:3],2)), round(b[2]-b[0],2), round(b[3]-b[1],2)))
    return sorted(out)
for nm, fn, mir in (('05',B.build_05,True),('05b',B.build_05b,True),('06',B.build_06,False)):
    man=fn()
    if mir: man = man.mirror([1,0,0]).translate([300.0,0,0])
    tm=B.to_tm(man)
    print('==',nm,np.round(tm.bounds,2).tolist())
    for z in (34,36,38,40,41,43,45):
        print('  z',z, rings(tm,2,z))
    # outline slices
    for z in (36, 40.5):
        sec=tm.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
        if sec is not None:
            p2,T=sec.to_2D()
            print('  outline z',z, [ (tuple(np.round(p.bounds,2))) for p in p2.polygons_full])
