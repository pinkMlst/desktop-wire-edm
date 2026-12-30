import sys, numpy as np, trimesh
R='project files'
sys.path.insert(0,R)
import build_rev3 as B
from r3_lib import *
print('CY0', B.CY0, 'SHAFT?')
def rings(m, axis, v):
    n=[0,0,0]; n[axis]=1; o=[0,0,0]; o[axis]=v
    sec = m.section(plane_origin=o, plane_normal=n)
    out=[]
    if sec is None: return out
    p2,T = sec.to_planar()
    for poly in p2.polygons_full:
        for ring in poly.interiors:
            c=np.array(ring.centroid.coords[0]); b=ring.bounds
            w3=T @ np.array([c[0],c[1],0,1.0])
            out.append((tuple(np.round(w3[:3],2)), round(b[2]-b[0],2), round(b[3]-b[1],2)))
    return sorted(out)
def show(name, man, mirror=False):
    if mirror: man = man.mirror([1,0,0]).translate([300.0,0,0])
    tm = B.to_tm(man)
    print('==', name, 'bounds', np.round(tm.bounds,2).tolist(), 'vol', round(tm.volume,1))
    return tm
for nm, fn, mir in (('05',B.build_05,True),('05b',B.build_05b,True),('06',B.build_06,False),('08',B.build_08,False),('08e',B.build_08e,False)):
    tm = show(nm, fn(), mir)
    for z in (36.0, 40.5, 168.0):
        rr = rings(tm, 2, z)
        if rr: print('  z=%.1f vertical holes:'%z, rr)
    for y in np.arange(tm.bounds[0][1]+0.5, tm.bounds[1][1], 1.0):
        rr = rings(tm, 1, y)
        if rr: print('  y=%.1f'%y, rr)
