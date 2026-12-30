import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
mode=sys.argv[1]
variant=sys.argv[2] if len(sys.argv)>2 else "plate"
S=sc.build(variant)
if mode!="none": apply(S,mode)
names=[n for n in S if not n.startswith("_")]
moved=set(moved_names(S))
MATED=sc.MATED
def pos(n,xw,yt):
    it=S[n]
    dy=(yt-YT_NOM) if it.grp=="y" else 0.0
    if mode=="rot" and n in moved and it.grp=="y": dy=-dy
    dx=(xw-XC) if it.grp=="x" else 0.0
    return it.man.translate([dx,dy,0.0]) if (dx or dy) else it.man
def bb(m): return np.array(m.bounding_box()).reshape(2,3)
hits={}
poses=[]
for xw in np.linspace(XW_MIN,XW_MAX,5):
    for yt in np.linspace(YT_MIN,YT_MAX,7):
        poses.append((xw,yt))
for xw,yt in poses:
    P={n:pos(n,xw,yt) for n in names}
    B={n:bb(P[n]) for n in names}
    for a in moved:
        for b in names:
            if a==b or (b in moved and b<a): continue
            if frozenset((a,b)) in MATED: continue
            if np.any(B[a][0]>B[b][1]+0.01) or np.any(B[b][0]>B[a][1]+0.01): continue
            v=(P[a]^P[b]).volume()
            if v>0.01:
                k=(a,b); hits.setdefault(k,[0,0.0]); hits[k][0]+=1; hits[k][1]=max(hits[k][1],v)
print(mode,variant,"poses",len(poses),"overlap pairs",len(hits))
for k,(c,v) in sorted(hits.items(),key=lambda kv:-kv[1][1]): print("  ",k,c,"poses max mm3",round(v,1))
