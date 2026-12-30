import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
S=sc.build("plate"); apply(S,"rot")
names=[n for n in S if not n.startswith("_")]
moved=set(moved_names(S))
base={("tnuts_03y","bar_R"),("tnuts_03y","bar_Rr"),("bolts_03y","bar_R"),("bolts_03y","bar_Rr"),("bolts_03y","tnuts_03y"),("blank","wire_cut")}
for yt in np.arange(110,153,1.0):
    dy=yt-YT_NOM
    bad=[]
    for xw in (XW_MIN, XC, XW_MAX, 74.0, 223.0):
        dx=xw-XC
        P={n:(S[n].man.translate([dx if S[n].grp=="x" else 0, dy if S[n].grp=="y" else 0,0])) for n in names}
        for a in moved:
            for b in names:
                if a==b or (a,b) in base or (b,a) in base: continue
                if b.startswith("rbolt") or a.startswith("rbolt") or b.startswith("roll") : continue
                v=(P[a]^P[b]).volume()
                if v>0.01: bad.append((a,b,round(xw,1),round(v,1)))
    if bad: print("yt",yt,sorted(set(bad))[:6])
print("done")
