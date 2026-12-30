import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
def run(mode):
    S=sc.build("plate")
    if mode=="rot": apply(S,"rot")
    if mode=="hyb":
        for n in moved_names(S):
            S[n].man = S[n].man.mirror([1,0,0]).translate([300.0,0,0])
        for n in ["p03_Y","bolts_03y","tnuts_03y","motY","shaftY","coupY","p04_Y","brgY"]:
            S[n].man = S[n].man.rotate([0,0,180]).translate([580.0,340.0,0.0])
    names=[n for n in S if not n.startswith("_")]
    print("==",mode)
    for yt in (YT_MIN,YT_NOM,YT_MAX):
        dy=yt-YT_NOM
        for a in ("nutY_preload","nutY_flange","p05b","p05","carY"):
            A=S[a].man.translate([0,dy,0])
            best=[]
            for b in ("coupY","p03_Y","motY","p04_Y","brgY","shaftY"):
                g=A.min_gap(S[b].man,80)
                best.append((b,round(g,2)))
            print(" yt",yt,a,sorted(best,key=lambda t:t[1])[:3])
run("rot"); run("hyb")
