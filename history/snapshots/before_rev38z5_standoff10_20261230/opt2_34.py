import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
S=sc.build(sys.argv[1] if len(sys.argv)>1 else "plate")
for n in moved_names(S):
    S[n].man = S[n].man.mirror([1,0,0]).translate([300.0,0,0])
ENDS=["p03_Y","bolts_03y","tnuts_03y","motY","shaftY","coupY","p04_Y","brgY"]
for n in ENDS:
    S[n].man = S[n].man.mirror([0,1,0]).translate([0.0,340.0,0.0])
S2=sc.build("plate"); apply(S2,"rot")
for n in ENDS+["p05","p05b","p06","utable"]:
    d=(S[n].man - S2[n].man).volume() + (S2[n].man - S[n].man).volume()
    print("diff vs rot",n,round(d,2))
names=[n for n in S if not n.startswith("_")]
moved=set(moved_names(S))
def bb(m): return np.array(m.bounding_box()).reshape(2,3)
hits={}
for yt in np.linspace(YT_MIN,YT_MAX,9):
  for xw in np.linspace(XW_MIN,XW_MAX,5):
    dy=yt-YT_NOM; dx=xw-XC
    P={}
    for n in names:
        it=S[n]; d=[dx if it.grp=="x" else 0, dy if it.grp=="y" else 0, 0]
        P[n]=it.man.translate(d) if any(d) else it.man
    Bx={n:bb(P[n]) for n in names}
    for a in moved:
        for b in names:
            if a==b or (b in moved and b<a): continue
            if frozenset((a,b)) in sc.MATED: continue
            if np.any(Bx[a][0]>Bx[b][1]+0.01) or np.any(Bx[b][0]>Bx[a][1]+0.01): continue
            v=(P[a]^P[b]).volume()
            if v>0.01: hits.setdefault((a,b),[]).append((round(xw,1),round(yt,1),round(v,1)))
for k,v in hits.items(): print(k,len(v),v[:3])
print("done")
