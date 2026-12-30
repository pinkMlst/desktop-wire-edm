import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
sc = S.build()
for n, it in sc.items():
    if n.startswith('_'): continue
    bb = it.man.bounding_box()
    if bb[3] > 100 and bb[0] < 180 and bb[4] > 230 and bb[1] < 310 and bb[5] > 100 and bb[2] < 235:
        print(n, it.kind, [round(v,1) for v in bb])
