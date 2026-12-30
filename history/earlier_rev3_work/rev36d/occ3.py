import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
sc = S.build()
names = [n for n in sc if not n.startswith('_')]
def occ(yr, xr, zr, step=2.0):
    xs = np.arange(xr[0], xr[1]+0.01, step); zs = np.arange(zr[1], zr[0]-0.01, -step)
    print('Y %.1f..%.1f  cols X=' % yr, ' '.join('%3d'%x for x in xs))
    legend={}
    for z in zs:
        row=''
        for x in xs:
            probe = box(x-step/2+0.05, x+step/2-0.05, yr[0], yr[1], z-step/2+0.05, z+step/2-0.05)
            hit='.'
            for n in names:
                bb = sc[n].man.bounding_box()
                if bb[3]<x-1 or bb[0]>x+1 or bb[4]<yr[0] or bb[1]>yr[1] or bb[5]<z-1 or bb[2]>z+1: continue
                if (probe ^ sc[n].man).volume() > 0.01:
                    hit = n[:3] if len(n)<4 else n[:4]; break
            row += '%4s'%hit
        print('%5.1f ' % z, row)
for yr in ((292.2, 299.8), (286.0, 291.8)):
    occ(yr, (100, 190), (100, 232), 3.0)
