import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
S=sc.build("plate"); apply(S,"rot")
names=[n for n in S if not n.startswith("_")]
grp=["p03_Y","motY","shaftY","coupY","screwY","brgY","p04_Y","bolts_03y","tnuts_03y","railY"]
def bb(m): return np.array(m.bounding_box()).reshape(2,3)
for a in grp:
    rows=[]
    for b in names:
        if b==a or b in grp: continue
        A=S[a].man; Bm=S[b].man
        ba,bmb=bb(A),bb(Bm)
        if np.any(ba[0]>bmb[1]+12) or np.any(bmb[0]>ba[1]+12): continue
        v=(A^Bm).volume()
        g=A.min_gap(Bm,15.0)
        rows.append((b,round(v,1),round(g,2)))
    rows.sort(key=lambda r:r[2])
    print(a,[round(v,1) for v in S[a].man.bounding_box()], rows[:7])
