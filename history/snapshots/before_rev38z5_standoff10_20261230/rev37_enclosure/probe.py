import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import to_tm
tm=to_tm(E.build_base())
print('partition A x=118.6, cols Y=346 355 366 372 377 380')
for z in np.arange(112,147,1.0):
    vals=[]
    for y in (346, 355, 366, 372, 377, 380):
        vals.append('#' if tm.contains([[118.6,y,z]])[0] else '.')
    print(round(z,1), ' '.join(vals))
print('lid, cols X=70 90 118.6 150 194 at Z 100')
tl=to_tm(E.build_lid())
for y in np.arange(378,385,0.5):
    vals=[]
    for x in (70, 90, 118.6, 150, 194):
        vals.append('#' if tl.contains([[x,y,100]])[0] else '.')
    print(y, ' '.join(vals))
