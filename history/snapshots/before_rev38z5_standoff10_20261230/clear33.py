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
for mount in ("p03_Y","p03_X"):
    res={}
    for (xw,yt) in poses:
        a=tm(sc.shifted(S[mount],xw,yt)); pa=a.sample(4000); ta=cKDTree(pa)
        for n in names:
            if n==mount or S[n].kind in ("hw","wire","cable") or n.startswith(("bolts","tnuts")): continue
            bb=S[n].bb; 
            m=tm(sc.shifted(S[n],xw,yt)); 
            if len(m.faces)==0: continue
            pb=m.sample(3000); d,_=ta.query(pb); dd=float(d.min())
            res[n]=min(res.get(n,1e9),dd)
    print(mount,[(k,round(v,1)) for k,v in sorted(res.items(),key=lambda t:t[1])[:9]])
