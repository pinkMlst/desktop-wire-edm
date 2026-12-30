import sys
sys.path.insert(0,"project files")
import numpy as np, trimesh
from scipy.spatial import cKDTree
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
def tm(m):
    me=m.to_mesh(); return trimesh.Trimesh(np.asarray(me.vert_properties)[:,:3],np.asarray(me.tri_verts),process=False)
poses=[(XC,YT_NOM)]+[(x,y) for x in (XW_MIN,XW_MAX) for y in (YT_MIN,YT_MAX)]
names=[n for n in S if not n.startswith("_")]
for mount in ("p13","p11","p14","p12","p17b"):
    res={}
    for (xw,yt) in poses:
        a=tm(sc.shifted(S[mount],xw,yt)); ta=cKDTree(a.sample(6000))
        for n in names:
            if n==mount or S[n].kind in ("wire","cable") or n.startswith(("lb_","pb_","pico","tc4420")): continue
            m=tm(sc.shifted(S[n],xw,yt))
            if len(m.faces)==0: continue
            d,_=ta.query(m.sample(3000)); res[n]=min(res.get(n,1e9),float(d.min()))
    print(mount,[(k,round(v,1)) for k,v in sorted(res.items(),key=lambda t:t[1])[:12]])
