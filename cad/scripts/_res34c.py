import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
import elec_rev32 as E
S=sc.build("plate")
for n in moved_names(S):
    S[n].man = S[n].man.mirror([1,0,0]).translate([300.0,0,0])
for n in ["p03_Y","bolts_03y","tnuts_03y","motY","shaftY","coupY","p04_Y","brgY"]:
    S[n].man = S[n].man.rotate([0,0,180]).translate([580.0,340.0,0.0])
body,lugs=E.res_local()
cx=41.0
shift=[cx-RES_C[0],0,0]
for n in ("res50w","res_screws","res_tnuts"):
    S[n].man=S[n].man.translate(shift)
print("res",[round(v,1) for v in S["res50w"].man.bounding_box()], "screws",[round(v,1) for v in S["res_screws"].man.bounding_box()])
names=[n for n in S if not n.startswith("_")]
def bb(m): return np.array(m.bounding_box()).reshape(2,3)
res=["res50w","res_screws","res_tnuts"]
hits={}
near=[]
for yt in np.linspace(YT_MIN,YT_MAX,9):
  for xw in np.linspace(XW_MIN,XW_MAX,5):
    dy=yt-YT_NOM; dx=xw-XC
    P={}
    for n in names:
        it=S[n]; d=[dx if it.grp=="x" else 0, dy if it.grp=="y" else 0, 0]
        P[n]=it.man.translate(d) if any(d) else it.man
    for a in res:
        for b in names:
            if b in res or a==b: continue
            A,Bm=P[a],P[b]
            ba,bmb=bb(A),bb(Bm)
            if np.any(ba[0]>bmb[1]+6) or np.any(bmb[0]>ba[1]+6): continue
            v=(A^Bm).volume()
            g=A.min_gap(Bm,8.0)
            if v>0.01: hits.setdefault((a,b),[]).append((round(xw,1),round(yt,1),round(v,1)))
            elif g<6.0: near.append((a,b,round(g,2),round(xw,1),round(yt,1)))
for k,v in hits.items(): print("HIT",k,len(v),v[:3])
seen=set()
for t in sorted(near,key=lambda t:t[2]):
    if (t[0],t[1]) in seen: continue
    seen.add((t[0],t[1])); print("near",t)
print("done")
