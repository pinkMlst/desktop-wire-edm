import scene_rev3 as S, numpy as np
from r3_lib import *
sc = S.build("plate")
for n in ("p08","p08e","carX","nutX_body","nutX_flange","p10"):
    V = np.asarray(sc[n].man.to_mesh().vert_properties)[:,:3]
    m = V[V[:,1]>340]
    print(n, "verts Y>340:", len(m), (np.round(m.min(0),1).tolist(), np.round(m.max(0),1).tolist()) if len(m) else None)
# p08 faces all: list z-range per y band
V = np.asarray(sc["p08"].man.to_mesh().vert_properties)[:,:3]
for y0 in (300,320,330,340,344):
    m = V[(V[:,1]>y0)]
    print("p08 Y>%d"%y0, np.round(m.min(0),1).tolist(), np.round(m.max(0),1).tolist())
