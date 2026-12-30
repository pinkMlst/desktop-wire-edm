import sys
sys.path.insert(0,'project files')
import numpy as np
import enclosure37_unified as E
import scene_rev3 as S
from r3_lib import *
base=E.build_base(); lid=E.build_lid()
enc=base+lid
sc=S.build()
OLD=('p11','p12','p13','p14','p15a','p15b')
xs=np.linspace(XC-70,XC+70,15); ys=np.linspace(YT_NOM-53.75,YT_NOM+53.75,9)
hits={}
for n,it in sc.items():
    if n.startswith('_') or n in OLD or n.startswith('lb_') or n.startswith('pb_') or n.startswith('pico') or n.startswith('tc4420') or n.startswith('sense_div') or n.startswith('uno_') or n.startswith('shield_') or n.startswith('a4988'): continue
    poses=[(0,0)] if it.grp=='' else ([(x-XC,0) for x in xs] if it.grp=='x' else [(0,y-YT_NOM) for y in ys])
    worst=0; mind=None
    for dx,dy in poses:
        m=it.man.translate([dx,dy,0])
        bb=m.bounding_box(); eb=enc.bounding_box()
        if bb[3]<eb[0]-6 or bb[0]>eb[3]+6 or bb[4]<eb[1]-6 or bb[1]>eb[4]+6 or bb[5]<eb[2]-6 or bb[2]>eb[5]+6: continue
        v=(m ^ enc).volume()
        if v>worst: worst=v
    if worst>0: hits[n]=round(worst,1)
    # distance via sampling if close
print('intersections',hits)
# nearest static parts
for n,it in sc.items():
    if n.startswith('_'): continue
    b=it.man.bounding_box()
    if n in ('motY','p03_Y','motX','p03_X','p04_X','tplr_bot_L','tplr_bot_R','psu_body','col_L','col_R','beam','bar_Rr','res50w'):
        print(n,[round(v,1) for v in b])
