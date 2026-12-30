import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
sc = S.build()
names = ['p08','p08d','p09','p10','motor_take','spool_take','shaft_take','ctie_f0','ctie_f1','p08f','wire_return','wire_sup_carr']
code = {'p08':'8','p08d':'D','p09':'9','p10':'T','motor_take':'M','spool_take':'S','shaft_take':'h','ctie_f0':'c','ctie_f1':'c','p08f':'F','wire_return':'w','wire_sup_carr':'w'}
def occ(yr, xr, zr, step=2.0):
    xs = np.arange(xr[0], xr[1]+0.01, step); zs = np.arange(zr[1], zr[0]-0.01, -step)
    print('Y %.1f..%.1f  cols X=' % yr, ' '.join('%3d'%x for x in xs))
    for z in zs:
        row=''
        for x in xs:
            probe = box(x-step/2+0.05, x+step/2-0.05, yr[0], yr[1], z-step/2+0.05, z+step/2-0.05)
            hit='.'
            for n in names:
                bb = sc[n].man.bounding_box()
                if bb[3]<x-1 or bb[0]>x+1 or bb[4]<yr[0] or bb[1]>yr[1] or bb[5]<z-1 or bb[2]>z+1: continue
                if (probe ^ sc[n].man).volume() > 0.01:
                    hit = code[n]; break
            row += '  ' + hit
        print('%5.1f ' % z, row)
for yr in ((283.0, 288.8), (289.0, 291.9)):
    occ(yr, (124, 176), (104, 200), 2.0)
