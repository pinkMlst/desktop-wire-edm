import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S, build_rev3 as B
from r3_lib import *
import numpy as np
sc = S.build('plate')
for n in ['utable','clamp0','clamp1','cscrew0','cnut0','cjack0','p05','p06','p09','tank','tank_rim','blank','p05b']:
    if n in sc: print(n, np.round(sc[n].man.bounding_box(),2))
print('SIDE_SLOT_X', B.SIDE_SLOT_X, 'YT_NOM', YT_NOM, 'CY0', B.CY0)
sc2 = S.build('small')
for n in sc2:
    if n.startswith(('cross','cb')): print(n, np.round(sc2[n].man.bounding_box(),2))
# neighbours of utable within 6 mm
ub = sc['utable'].man.bounding_box()
for n,it in sc.items():
    if n.startswith('_') or n=='utable': continue
    bb = it.man.bounding_box()
    if all(bb[i] < ub[i+3]+6 and bb[i+3] > ub[i]-6 for i in range(3)):
        print('near', n, np.round(bb,2))
