import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
S=sc.build("plate"); apply(S,"rot")
for yt in np.linspace(YT_MIN,YT_MAX,7):
    dy=yt-YT_NOM
    row=[]
    for a,b in (("utable","tank"),("utable","p09"),("p06","tank_rim"),("clamp0","p09"),("clamp1","p09"),("utable","wire_return"),("p05b","p09"),("nutY_preload","p09")):
        A=S[a].man.translate([0,dy,0]) if S[a].grp=="y" else S[a].man
        o=A^S[b].man
        if o.volume()>0.01: row.append((a,b,round(o.volume(),1),[round(v,1) for v in o.bounding_box()]))
    print(round(yt,1),row)
