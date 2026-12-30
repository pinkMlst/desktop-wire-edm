import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
import build_rev3 as B, motor_mounts33 as MM
from r3_lib import *
def mesh(m): return to_tm(m)
def variants(tm):
    out={}
    for name,R in {
      "mirrorX": np.diag([-1,1,1,1.0]),
      "rotZ180": np.diag([-1,-1,1,1.0]),
      "rotX180": np.diag([1,-1,-1,1.0]),
      "rotY180": np.diag([-1,1,-1,1.0]),
      "mirrorY": np.diag([1,-1,1,1.0]),
    }.items():
        t=tm.copy(); t.apply_transform(R); out[name]=t
    return out
def same(a,b):
    # compare after centering and aligning bbox; use sampled distance
    a=a.copy(); b=b.copy()
    a.apply_translation(-a.bounds.mean(0)); b.apply_translation(-b.bounds.mean(0))
    if not np.allclose(a.extents,b.extents,atol=0.05): return False, None
    from scipy.spatial import cKDTree
    pa=a.sample(4000) if hasattr(a,"sample") else trimesh.sample.sample_surface(a,4000)[0]
    pb=trimesh.sample.sample_surface(b,4000)[0]
    d1=cKDTree(pb).query(pa)[0].max(); d2=cKDTree(pa).query(pb)[0].max()
    return max(d1,d2)<0.15, round(max(d1,d2),3)
for nm,fn in (("r3_05",B.build_05),("r3_05b",B.build_05b),("r3_06",B.build_06),("r3_04y",B.build_04y),("r3_03y",MM.build_03y),("r3_07",B.build_07)):
    tm=mesh(fn())
    res=[]
    for vn,vt in variants(tm).items():
        ok,d=same(tm,vt)
        res.append(f"{vn}:{'SAME' if ok else 'diff'}({d})")
    print(nm, " ".join(res))
