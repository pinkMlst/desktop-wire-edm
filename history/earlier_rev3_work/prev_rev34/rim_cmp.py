import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
import numpy as np, trimesh
import scene_rev2 as srr
def inner(m,z):
    sec=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
    if sec is None: return None
    p2,_=sec.to_planar()
    # polygons: use closed paths
    polys=p2.polygons_full
    out=[]
    for pg in polys:
        for ring in pg.interiors:
            xy=np.array(ring.coords); out.append((xy[:,0].min(),xy[:,0].max(),xy[:,1].min(),xy[:,1].max()))
    return polys, out
for n in ["edm_tank_top_rim_installed_orientation.stl","edm_tank_top_rim_v4_notruss_sloppy_installed_orientation.stl"]:
    m=trimesh.load(srr.RIMS+n); print(n)
    for z in (-12,-10,-8,-6,-4,-3,-2,-1,0,1,2):
        sec=m.section(plane_origin=[0,0,z],plane_normal=[0,0,1])
        if sec is None: print(z,"none"); continue
        v=sec.vertices[:, :2]
        # outer ext, and for inner: take vertices of each entity loop, find loops
        loops=[]
        for ent in sec.entities:
            pts=sec.vertices[ent.points][:,:2]; loops.append(pts)
        # group via discrete
        d=sec.discrete
        info=[]
        for pts in d:
            pts=np.array(pts)[:, :2]; info.append((round(pts[:,0].min(),2),round(pts[:,0].max(),2),round(pts[:,1].min(),2),round(pts[:,1].max(),2)))
        info=sorted(info,key=lambda t:(t[1]-t[0]))
        print(z,info[:4])
