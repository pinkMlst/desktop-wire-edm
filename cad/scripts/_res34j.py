import sys; sys.path.insert(0,"project files")
import numpy as np
exec(open("project files").read())
import elec_rev32 as E
S=sc.build("plate")
for n in moved_names(S):
    S[n].man = S[n].man.mirror([1,0,0]).translate([300.0,0,0])
for n in ["p03_Y","bolts_03y","tnuts_03y","motY","shaftY","coupY","p04_Y","brgY"]:
    S[n].man = S[n].man.mirror([0,1,0]).translate([0.0,340.0,0.0])
body,lugs=E.res_local()
names=[n for n in S if not n.startswith("_") and not n.startswith("res")]
for cx in (1.0, 5.0, 10.0, 20.0, 30.0, 36.0):
  for cy in (330.0,):
    R=(body+lugs).translate([cx,cy,20.0])
    out=[]
    for b in names:
        o=R^S[b].man
        if o.volume()>0.01: out.append((b,round(o.volume(),1)))
    gaps=[]
    for b in names:
        g=R.min_gap(S[b].man,8.0)
        if g<8.0 and (R^S[b].man).volume()<0.01: gaps.append((b,round(g,2)))
    print(cx,cy,"bbox",[round(v,1) for v in R.bounding_box()],"overlaps",out,"gaps",sorted(gaps,key=lambda t:t[1]))
# what is near rear-left top
for n in names:
    bb=S[n].man.bounding_box()
    if bb[0]<75 and bb[3]>-40 and bb[1]<350 and bb[4]>315 and bb[5]>19.9:
        print("near",n,[round(float(v),1) for v in bb])
