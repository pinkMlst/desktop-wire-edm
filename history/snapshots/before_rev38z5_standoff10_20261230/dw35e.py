import sys; sys.path.insert(0,".")
import numpy as np, trimesh
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
# measure bores in scene
for nm in ("p08","p08f"):
    t=to_tm(S[nm].man)
    for xx in (XC-13, XC+13):
        zs=np.arange(160.0,179.5,0.1)
        # width of void along x through (xx, 303.5)
        res=[]
        for z in zs:
            xs=np.arange(xx-4,xx+4,0.02)
            ins=t.contains(np.array([[x,303.5,z] for x in xs]))
            c=len(xs)//2
            if ins[c]: res.append((round(z,1),"solid")); continue
            i=c; j=c
            while i>0 and not ins[i]: i-=1
            while j<len(xs)-1 and not ins[j]: j+=1
            res.append((round(z,1), round(xs[j]-xs[i],2)))
        print(nm, xx, [r for r in res if r[0] in (161.0,161.5,161.9,162.1,163.0,166.9,167.1,170.0,172.9,173.1,175.0,177.9,178.1)])
for a in ("p08","p08f"):
    for n,it in S.items():
        if n.startswith("_") or n==a: continue
        v=(S[a].man ^ it.man).volume()
        if v>0.01 and n not in ("p08","p08f"): print("overlap",a,n,round(v,2))
# distances dowel bore to screws
print("boss bbox", [round(float(v),2) for v in S["p08f"].man.bounding_box()])
