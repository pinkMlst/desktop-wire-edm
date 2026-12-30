import trimesh, numpy as np
for f in ["r3_15a_uno_enclosure_base_x1.stl","r3_11_power_box_base_x1.stl","r3_13_logic_box_base_x1.stl"]:
    m=trimesh.load(f)
    # find vertical cylindrical faces: faces with normal horizontal
    n=m.face_normals; c=m.triangles_center
    sel=(np.abs(n[:,2])<1e-3)
    # group vertices of candidate hole rings by clustering centers via section at several z
    print(f, m.bounds.round(2).tolist())
    z0,z1=m.bounds[:,2]
    for zz in np.linspace(z0+0.3, z1-0.3, 40):
        sec=m.section(plane_origin=[0,0,zz], plane_normal=[0,0,1])
        if sec is None: continue
        for e in sec.discrete:
            e=np.array(e)
            w=e.max(0)-e.min(0)
            if 2.4<w[0]<3.0 and 2.4<w[1]<3.0:
                ctr=(e.max(0)+e.min(0))/2
                print(round(zz,2), w.round(2).tolist(), ctr.round(2).tolist())
