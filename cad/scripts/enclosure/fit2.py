import sys
sys.path.insert(0,'project files')
import enclosure37_unified as E
from r3_lib import *
base=E.build_base()
lg=box(E.LB[0],E.LB[1],E.BD_Y0,E.BD_Y0+1.6,E.LB_Z[0],E.LB_Z[1])
un=box(E.UB[0],E.UB[1],E.BD_Y0,E.BD_Y0+1.6,E.UB_Z[0],E.UB_Z[1])
for nm,m in (('logic',lg),('uno',un)):
    x=m^base
    print(nm, round(x.volume(),2), [round(v,2) for v in x.bounding_box()])
    for c in x.decompose():
        print('   ', round(c.volume(),2), [round(v,2) for v in c.bounding_box()])
print('screws', E.LID_SCREWS)
print('holes', E.board_holes())
