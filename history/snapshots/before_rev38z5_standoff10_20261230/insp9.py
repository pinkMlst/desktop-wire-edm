
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
tm = to_tm(S["p13"].man)
for yy in np.arange(361.0, 366.0, 0.25):
    sec = tm.section(plane_origin=[0,yy,0], plane_normal=[0,1,0])
    n = 0 if sec is None else sum(1 for e in sec.discrete if (np.asarray(e)[:,0].max()-np.asarray(e)[:,0].min()) < 20 and 60 < np.asarray(e)[:,0].mean() < 150 and abs(np.asarray(e)[:,2].mean()-138)<30)
    print("Y=%.2f" % yy, n)
