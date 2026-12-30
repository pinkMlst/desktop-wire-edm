import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
S=sc.build("plate")
for n in moved_names(S):
    S[n].man = S[n].man.mirror([1,0,0]).translate([300.0,0,0])
for n in ["p03_Y","bolts_03y","tnuts_03y","motY","shaftY","coupY","p04_Y","brgY"]:
    S[n].man = S[n].man.rotate([0,0,180]).translate([580.0,340.0,0.0])
for a,b in (("p03_Y","bar_Rr"),("p03_Y","bar_R"),("p03_Y","beam"),("p03_Y","col_R"),("p04_Y","bar_F"),("p04_Y","bar_R")):
    o=S[a].man^S[b].man
    print(a,b,round(o.volume(),1),[round(v,1) for v in o.bounding_box()] if o.volume()>0 else "")
# also pure rotation placement
S2=sc.build("plate"); apply(S2,"rot")
for a,b in (("p03_Y","bar_Rr"),("p03_Y","bar_R"),("p03_Y","beam"),("p03_Y","col_R"),("p04_Y","bar_F")):
    o=S2[a].man^S2[b].man
    print("rot",a,b,round(o.volume(),1),[round(v,1) for v in o.bounding_box()] if o.volume()>0 else "")
print("rot p03", [round(v,1) for v in S2["p03_Y"].man.bounding_box()])
