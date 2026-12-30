import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
S=sc.build("plate"); apply(S,"rot")
names=[n for n in S if not n.startswith("_")]
for a in ("p03_Y","motY","coupY","p04_Y","railY"):
    rows=[]
    for b in names:
        if b==a: continue
        if S[b].grp!="" : continue
        A=S[a].man; Bm=S[b].man
        ba=np.array(A.bounding_box()).reshape(2,3); bmb=np.array(Bm.bounding_box()).reshape(2,3)
        if np.any(ba[0]>bmb[1]+25) or np.any(bmb[0]>ba[1]+25): continue
        rows.append((b,round(A.min_gap(Bm,30.0),2),round((A^Bm).volume(),1)))
    print(a, sorted(rows,key=lambda r:r[1])[:8])
# baseline motor gaps for comparison
S0=sc.build("plate")
for a in ("motY","p03_Y"):
    print("orig",a,[ (b, round(S0[a].man.min_gap(S0[b].man,30),2)) for b in ("p15a","bar_F","bar_L")])
