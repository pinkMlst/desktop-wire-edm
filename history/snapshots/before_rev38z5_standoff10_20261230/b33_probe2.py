import scene_rev3 as S, numpy as np, trimesh
sc = S.build("plate")
from r3_lib import *
for nm in ("p13","p11"):
    tm = to_tm(sc[nm].man)
    print(nm, tm.bounds.round(1).tolist())
    # slice along planes just inside +X outer wall
    xs = (tm.bounds[0][0]+tm.bounds[1][0])/2
    wall_x = (143.0, 142.0) if nm=="p13" else (167.0,)
    for x in wall_x:
        sec = tm.section(plane_origin=[x,0,0], plane_normal=[1,0,0])
        if sec is None: print("no sec"); continue
        p2, T = sec.to_planar()
        poly = p2.polygons_full
        for pg in poly:
            print(" x=%s exterior bounds"%x, np.round(pg.bounds,1).tolist(), "holes", [np.round(np.array(h.bounds),1).tolist() for h in pg.interiors])
