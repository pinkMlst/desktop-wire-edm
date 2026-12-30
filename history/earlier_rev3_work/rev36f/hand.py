import trimesh, numpy as np, itertools
exec(open('cmp.py').read().split('R=')[0])
base='project files'
cur={'05':base+'r3_05_y_left_riser_bridge_x1.stl','06':base+'r3_06_y_right_roller_yoke_riser_bridge_x1.stl','05b':base+'r3_05b_y_nut_tower_x1.stl'}
olds={
'05':['_prev_rev33h/r3_05_y_left_riser_bridge_x1.stl','_prev_rev34/r3_05_y_left_riser_bridge_x1.stl','_archive/r3_05_y_left_riser_bridge_x1_rev35_pre_captive_nut.stl','_bk_pre33h/r3_05_y_left_riser_bridge_x1.stl'],
'06':['_prev_rev33h/r3_06_y_right_roller_yoke_riser_bridge_x1.stl','_prev_rev34/r3_06_y_right_roller_yoke_riser_bridge_x1.stl'],
'05b':['_prev_rev33h/r3_05b_y_nut_tower_x1.stl','_prev_rev34/r3_05b_y_nut_tower_x1.stl','_archive/r3_05b_y_nut_tower_x1_rev35e_pre_nut_brackets.stl','_archive/r3_05b_rev34_mirrored_rev33i_reference.stl','project files'],
}
for k,lst in olds.items():
    A=trimesh.load(cur[k])
    for o in lst:
        p=o if o.startswith('/') else base+o
        Bm=trimesh.load(p)
        res=match(A,Bm)
        print(k, o, 'vol', round(Bm.volume,1), 'best', None if res is None else (round(float(res[0]),4), 'det', res[2]))
