import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
f=to_tm(S["p08f"].man); a=to_tm(S["p08"].man)
for zz in (169.0, 170.0, 174.0):
  for xx in (137.0, 141.5, 150.0, 158.5, 163.0):
    ys=np.arange(290,352,0.25)
    ins=f.contains(np.array([[xx,y,zz] for y in ys]))
    segs=[]; st=None
    for y,i in zip(ys,ins):
        if i and st is None: st=y
        if not i and st is not None: segs.append((st,y)); st=None
    if st is not None: segs.append((st,ys[-1]))
    print("z",zz,"x",xx,"p08f Y spans",[(round(p,2),round(q,2)) for p,q in segs])
# cradle front tabs extent
for xx in (137.0,163.0):
    ys=np.arange(300,320,0.25)
    ins=f.contains(np.array([[xx,y,170.0] for y in ys]))
    print(xx, [(round(y,2),bool(i)) for y,i in zip(ys,ins) if True][:0])
