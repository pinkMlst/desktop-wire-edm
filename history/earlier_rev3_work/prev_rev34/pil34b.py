import trimesh, numpy as np, collections
for f in ["r3_15a_uno_enclosure_base_x1.stl","r3_11_power_box_base_x1.stl","r3_13_logic_box_base_x1.stl"]:
    m=trimesh.load(f); z0,z1=m.bounds[:,2]
    hits=collections.defaultdict(list)
    for zz in np.arange(z0+0.1, z1-0.05, 0.1):
        sec=m.section(plane_origin=[0,0,zz], plane_normal=[0,0,1])
        if sec is None: continue
        for e in sec.discrete:
            e=np.array(e); w=e.max(0)-e.min(0)
            if 2.3<w[0]<3.0 and abs(w[0]-w[1])<0.05:
                ctr=(e.max(0)+e.min(0))/2
                hits[(tuple(ctr[:2].round(1)), round(w[0],2))].append(zz)
    print(f)
    for (c,d),zs in sorted(hits.items()):
        print("  center",c,"dia",d,"z",round(min(zs),2),"..",round(max(zs),2),"span",round(max(zs)-min(zs)+0.1,2))
