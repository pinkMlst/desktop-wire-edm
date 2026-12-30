import trimesh, numpy as np, sys
def holes(path, axis, v, label):
    m = trimesh.load(path)
    n=[0,0,0]; n[axis]=1
    o=[0,0,0]; o[axis]=v
    sec = m.section(plane_origin=o, plane_normal=n)
    out=[]
    if sec is not None:
        p2, T = sec.to_planar()
        for poly in p2.polygons_full:
            for ring in poly.interiors:
                c = np.array(ring.centroid.coords[0]); b = ring.bounds
                w3 = T @ np.array([c[0],c[1],0,1.0])
                out.append((tuple(np.round(w3[:3],2)), round(b[2]-b[0],2), round(b[3]-b[1],2)))
    print(label, path.split('/')[-1], 'bounds', np.round(m.bounds,2).tolist(), 'ext', np.round(m.extents,2).tolist(), 'vol', round(m.volume,1))
    for q in sorted(out, key=lambda t:(t[0][0],t[0][1],t[0][2])): print('   hole', q)
R='project files'
A=R+'_archive/'
Q='project files'
# print orientation of r3_05 is yfront: check ROT
sys.path.insert(0,R)
import build_rev3 as B
print({k:v for k,v in B.ROT.items()})
