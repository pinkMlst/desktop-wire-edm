import sys
sys.path.insert(0, 'project files')
import build_rev3 as B, scene_rev3 as S
from r3_lib import *
import numpy as np
sc = S.build()
names = ['p08','p08d','p09','p10','motor_take','spool_take','shaft_take','ctie_f0','ctie_f1','p08f','wire_return','wire_sup_carr','tank_rim']
# occupancy map in Y-Z for X range, print '#' if any named solid occupies
def occ(xr, yr, zr, step=2.0):
    x0,x1 = xr
    ys = np.arange(yr[0], yr[1]+0.01, step); zs = np.arange(zr[1], zr[0]-0.01, -step)
    print('X %.1f..%.1f  cols Y=' % xr, ' '.join('%d'%(y%100) for y in ys))
    for z in zs:
        row=''
        for y in ys:
            probe = box(x0, x1, y-step/2+0.05, y+step/2-0.05, z-step/2+0.05, z+step/2-0.05)
            hit='.'
            for n in names:
                if n not in sc: continue
                bb = sc[n].man.bounding_box()
                if bb[3]<x0 or bb[0]>x1 or bb[4]<y-1 or bb[1]>y+1 or bb[5]<z-1 or bb[2]>z+1: continue
                if (probe ^ sc[n].man).volume() > 0.01:
                    hit = {'p08':'8','p08d':'D','p09':'9','p10':'T','motor_take':'M','spool_take':'S','shaft_take':'h','ctie_f0':'c','ctie_f1':'c','p08f':'F','wire_return':'w','wire_sup_carr':'w','tank_rim':'r'}[n]
                    break
            row += hit + ' '
        print('%5.1f ' % z, row)
for xr in ((139.7, 160.0), (126.0, 133.9)):
    occ(xr, (244, 292), (104, 200), 2.0)
