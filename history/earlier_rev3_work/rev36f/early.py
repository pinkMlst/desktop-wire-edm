import trimesh, numpy as np, itertools
exec(open('cmp.py').read().split('R=')[0])
R='project files'
Q='project files'
cands=[Q+'r3_05_y_left_riser_bridge_x1_xy1006.stl', R+'_archive/r3_05_y_left_riser_bridge_x1_rev35c_575slot.stl', R+'_archive/r3_05_y_left_riser_bridge_x1_rev35_pre_captive_nut.stl', R+'_prev_rev34/r3_05_y_left_riser_bridge_x1.stl', R+'_prev_rev33h/r3_05_y_left_riser_bridge_x1.stl']
cur=trimesh.load(R+'r3_05_y_left_riser_bridge_x1.stl')
for c in cands:
    m=trimesh.load(c)
    print(c.split('/')[-1], np.round(m.extents,2), round(m.volume,1), match(cur,m))
# handedness vs unmirrored build
import sys
sys.path.insert(0,R)
import build_rev3 as B
eng=B.to_tm(B.build_05())
for c in cands:
    print('  vs unmirrored build', c.split('/')[-1], match(eng, trimesh.load(c)))
