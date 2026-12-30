import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
body,lugs=E.res_local()
S=sc.build("plate")
for th in (0.0, 10.0, -10.0, 20.0, -20.0, 28.3, -28.3):
    for cx in (41.0,):
        m=(body+lugs).rotate([0,0,th]).translate([cx,330.0,20.0])
        bb=m.bounding_box()
        # ear positions
        ears=[]
        c,s=np.cos(np.radians(th)),np.sin(np.radians(th))
        for ex,ey in ((-20,-10.75),(20,10.75)):
            ears.append((round(cx+ex*c-ey*s,2), round(330+ex*s+ey*c,2)))
        print("th",th,"bbox",[round(v,1) for v in bb],"ears",ears, "ears in slot Y 327..333:", all(327<=e[1]<=333 for e in ears))
