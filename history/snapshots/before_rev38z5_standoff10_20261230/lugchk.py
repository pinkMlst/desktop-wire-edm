import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import to_tm
S=sc.build("plate")
m=to_tm(S["p13"].man); v=m.vertices
for (bx,bz) in [(72,68),(72,80)]:
    sel=v[(v[:,1]>346)]
    d=np.hypot(sel[:,0]-bx,sel[:,2]-bz)
    print("bolt",bx,bz,"min XZ dist to any box vertex behind plate:",round(d.min(),2), "at",sel[d.argmin()].round(1))
sel=v[(v[:,1]>346)&(abs(v[:,0]-72)<12)&(v[:,2]<100)]
print(sel[:,0].min(),sel[:,0].max(),sel[:,2].min(),sel[:,2].max(), sel[:,1].min(), sel[:,1].max())
b=to_tm(S["bolts_br_L"].man); bv=b.vertices
for z in (68,80):
  s2=bv[abs(bv[:,2]-z)<4]; s2=s2[abs(s2[:,0]-72)<4]; print("bolt head extents z",z, s2[:,1].min(),s2[:,1].max(), s2[:,0].min(), s2[:,0].max())
