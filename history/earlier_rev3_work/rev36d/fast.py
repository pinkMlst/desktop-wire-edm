import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S, build_rev3 as B
from r3_lib import *
import numpy as np
for var in ('plate','small'):
    sc = S.build(var)
    names=[n for n in sc if not n.startswith('_')]
    F = {}
    for i, zz in enumerate(B.TK_MOUNT_Z_36D):
        xx = B.TK_MOUNT_X_36D
        F['tk36d_bolt_%d'%i] = cyl_y(3.0, B.TK_FL_Y0, B.TK_FL_Y0 + 12.0, xx, zz) + cyl_y(5.5, B.TK_FL_Y0 - 3.0, B.TK_FL_Y0, xx, zz, 6)
        F['tk36d_nut_%d'%i] = B.hexprism_y(5.43, B.TK_SLOT_Y0_36D + 0.2, B.TK_SLOT_Y0_36D + 2.6, xx, zz) - cyl_y(2.5, 290, 300, xx, zz)
    # M4 gearbox bolts: head seated in counterbore (X 137.1..139.6 is counterbore; button head ~2.2 high), shank into gearbox
    k=0
    for dy in (-14.0, 14.0):
        for dz in (-11.0, 29.0):
            y, z = TK_Y+dy, TK_Z+dz
            F['m4_gb_%d'%k] = cyl_x(4.0, 126.0, 137.1, y, z) + cyl_x(7.6, 137.1, 139.4, y, z, 6)
            k+=1
    bad=0
    for fn_, fm in F.items():
        fb = fm.bounding_box(); hits=[]
        for n in names:
            bb = sc[n].man.bounding_box()
            if bb[3] < fb[0] or bb[0] > fb[3] or bb[4] < fb[1] or bb[1] > fb[4] or bb[5] < fb[2] or bb[2] > fb[5]: continue
            v = (fm ^ sc[n].man).volume()
            if v > 0.01: hits.append((n, round(v,2)))
        for gn, gm in F.items():
            if gn <= fn_: continue
            v = (fm ^ gm).volume()
            if v > 0.01: hits.append((gn, round(v,2)))
        bad += len(hits)
        print(var, fn_, 'overlaps', hits)
    print(var, 'fastener overlaps:', bad)
    # clearances of new r3_10 / flange to neighbours
    p10 = sc['p10'].man
    for n in ('motor_take','spool_take','shaft_take','p08d','p08f','p09','p08','ctie_f0','ctie_f1','wire_return','wire_sup_carr','nutX_flange'):
        if n not in sc: continue
        a, b = p10, sc[n].man
        # min distance via sampling? use manifold: gap test by expanding not available; report overlap and bbox gap
        v = (a ^ b).volume()
        print('   p10 vs', n, 'overlap', round(v,3))
