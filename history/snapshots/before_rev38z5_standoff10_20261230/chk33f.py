import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc, numpy as np, trimesh
from r3_lib import *
from shapely.geometry import Polygon
S=sc.build("plate")
for a,b in (("nutX_flange","p08"),("nutY_flange","p05"),("nutX_flange","p08e"),("nutY_flange","p05b"),("p08e","p08f")):
    print(a,b,"overlap",(S[a].man^S[b].man).volume())
m=to_tm(S["p08f"].man)
sec=m.section([1,0,0],[171,0,0])
for e in sec.discrete:
    p=np.asarray(e)[:,1:]
    q=[(round(a,1),round(b,1)) for a,b in p if b<203]
    print(len(q), q)
for f in ["r3_05_y_left_riser_bridge_x1.stl","r3_08_moving_c_frame_carriage_x1.stl","r3_08f_spool_cradle_x1.stl"]:
    for d in ("","_bk_pre33f/"):
        mm=trimesh.load("project files"+d+f); print(d+f, mm.extents.round(2), round(mm.volume/1000,2), mm.is_watertight, len(mm.split()))
