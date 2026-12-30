import sys
sys.path.insert(0,'project files')
import numpy as np
import enclosure37_unified as E
from r3_lib import *
base=E.build_base(); lid=E.build_lid()
print('lid vs base overlap', round((lid^base).volume(),3))
# board proxies in bays
lg=box(E.LB[0],E.LB[1],E.BD_Y0,E.BD_Y0+1.6,E.LB_Z[0],E.LB_Z[1])
pw=box(E.PB[0],E.PB[1],E.BD_Y0,E.BD_Y0+1.6,E.LB_Z[0],E.LB_Z[1])
un=box(E.UB[0],E.UB[1],E.BD_Y0,E.BD_Y0+1.6,E.UB_Z[0],E.UB_Z[1])
# uno stack envelope
ust=box(E.UB[0],E.UB[1],E.BD_Y0,E.BD_Y0+E.COMP_H,E.UB_Z[0],E.UB_Z[1])
usb=box(E.USB_CX-6.0,E.USB_CX+6.0,E.BD_Y0+1.6,E.BD_Y0+1.6+10.9,E.UB_Z[1],E.UB_Z[1]+6.3)
pst=box(E.PB[0],E.PB[1],E.BD_Y0,E.BD_Y0+27.0+1.6,E.LB_Z[0],E.LB_Z[1])
lst=box(E.LB[0],E.LB[1],E.BD_Y0,E.BD_Y0+1.6+12.0,E.LB_Z[0],E.LB_Z[1])
for nm,m in (('logic',lg),('power',pw),('uno',un),('uno_stack',ust),('usb',usb),('power_stack',pst),('logic_stack',lst)):
    print(nm,'overlap base',round((m^base).volume(),2),'lid',round((m^lid).volume(),2), 'bb',[round(v,1) for v in m.bounding_box()])
print('bays', E.IX0, E.P_A, E.P_B, E.IX1)
print('logic bay', E.IX0, E.P_A[0], 'power', E.P_A[1], E.P_B[0], 'uno', E.P_B[1], E.IX1)
print('gaps logic', E.LB[0]-E.IX0, E.P_A[0]-E.LB[1], 'power', E.PB[0]-E.P_A[1], E.P_B[0]-E.PB[1], 'uno', E.UB[0]-E.P_B[1], E.IX1-E.UB[1])
