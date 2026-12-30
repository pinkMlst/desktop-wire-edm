import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
sc = S.build()
for n, it in sc.items():
    if n.startswith('_'): continue
    bb = it.man.bounding_box()
    if bb[3] > 110 and bb[0] < 185 and bb[4] > 285 and bb[1] < 345 and bb[5] > 120 and bb[2] < 235:
        print(n, it.kind, it.grp, [round(v,1) for v in bb])
print(len([n for n in sc if not n.startswith('_')]))
