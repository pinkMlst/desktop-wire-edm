import sys; sys.path.insert(0,".")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S=sc.build("plate")
a=to_tm(S["p08d"].man)
for xx in (150.0,):
  for yy in np.arange(130, 292, 4.0):
    s=a.section([0,1,0],[0,yy,0])
    if s is None: continue
    # vertical line scans at several x
    row=[]
    for x in (132,136,141,145,150,155,159,164,168):
        zs=[]
        # intersect vertical line
        from shapely.geometry import LineString
        p2,_=s.to_planar()
        continue
    pts=np.vstack([np.array(e) for e in s.discrete])
    row.append((round(pts[:,0].min(),1),round(pts[:,0].max(),1)))
    print(round(yy,0), row, "z", round(pts[:,2].min(),1), round(pts[:,2].max(),1))
# use contains on grid
for yy in [132,140,150,160,170,180,186,190,198,205,215,230,250,267,285,290]:
    line=""
    for x in np.arange(126.5,174,1.0):
        col=""
        for z in np.arange(188.5,228,2.0):
            col += "#" if a.contains([[x,yy,z]])[0] else "."
        line += col[::-1][::4] + "|"
    print(yy, line)
