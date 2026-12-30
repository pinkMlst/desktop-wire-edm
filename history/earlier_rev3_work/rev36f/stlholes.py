import sys, numpy as np, trimesh
sys.path.insert(0,'project files')
import build_rev3 as B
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
            out.append((tuple(np.round(w3[:3],2)), round(b[2]-b[0],2), round(b[3]-b[1],2)))
    return sorted(out, key=lambda t:t[0])
def unprint(path, orient):
    tm = trimesh.load(path)
    # reverse _orient: subtract? we don't know b0. Apply inverse rotation, then compare shapes.
    Rm = np.eye(4); Rm[:3,:3] = np.array(B.ROT[orient], float)
    tm.apply_transform(np.linalg.inv(Rm))
    return tm
import glob
files = sys.argv[1:]
for f in files:
    m = trimesh.load(f)
    print('##', f.split('/')[-1], 'print bounds', np.round(m.bounds,2).tolist(), 'vol', round(m.volume,1), 'wt', m.is_watertight)
    # try each orientation inverse and report vertical (eng Z) holes
    for orient in ('yfront','xface','flat'):
        t = unprint(f, orient)
        hs=[]
        for z in np.linspace(t.bounds[0][2]+0.3, t.bounds[1][2]-0.3, 40):
            for h in rings(t, 2, z):
                key=(h[0][0],h[0][1],h[1])
                if key not in [(a[0],a[1],a[2]) for a in hs]: hs.append((h[0][0],h[0][1],h[1],h[2],round(z,1)))
        hy=[]
        for y in np.linspace(t.bounds[0][1]+0.3, t.bounds[1][1]-0.3, 30):
            for h in rings(t, 1, y):
                key=(h[0][0],h[0][2],h[1])
                if key not in [(a[0],a[1],a[2]) for a in hy]: hy.append((h[0][0],h[0][2],h[1],h[2]))
        print('  inv', orient, 'bounds', np.round(t.bounds,2).tolist())
        print('    Z-holes (x,y,dx,dy,z):', hs)
        print('    Y-holes (x,z,dx,dz):', hy)
