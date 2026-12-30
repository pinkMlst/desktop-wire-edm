import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
S=sc.build("plate"); apply(S,"rot")
def sh(n,yt):
    it=S[n]; dy=(yt-YT_NOM) if it.grp=="y" else 0.0
    if it.grp=="y": dy=-dy
    return it.man.translate([0,dy,0])
for yt in (YT_MIN,YT_NOM,YT_MAX):
    for a,b in (("utable","tank"),("utable","p09"),("p06","tank_rim"),("clamp0","tank")):
        o=sh(a,yt)^sh(b,yt)
        if o.volume()>0.01: print(yt,a,b,round(o.volume(),1),[round(v,1) for v in o.bounding_box()])
print("YT",YT_MIN,YT_NOM,YT_MAX)
for n in ("tank","tank_rim","p09","utable"):
    print(n,[round(v,1) for v in S[n].man.bounding_box()])
