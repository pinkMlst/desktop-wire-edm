import trimesh, numpy as np, itertools, sys
def canon(m):
    return m
def match(a, b):
    # try all 24 rotations + reflections, align bbox min, compare volume of intersection
    best=None
    mats=[]
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1,-1),repeat=3):
            M=np.zeros((3,3))
            for i,p in enumerate(perm): M[i,p]=signs[i]
            if abs(np.linalg.det(M))<0.5: continue
            mats.append(M)
    for M in mats:
        t=b.copy(); T=np.eye(4); T[:3,:3]=M; t.apply_transform(T)
        t.apply_translation(a.bounds[0]-t.bounds[0])
        if np.max(np.abs(t.extents-a.extents))>0.05: continue
        try:
            inter = trimesh.boolean.intersection([a,t], engine='manifold')
            v = inter.volume
        except Exception as e:
            v=-1
        frac = v/a.volume
        if best is None or frac>best[0]: best=(frac, M.tolist(), round(np.linalg.det(M)))
    return best
R='project files'
Q='project files'
pairs = [
 (R+'r3_05_y_left_riser_bridge_x1.stl', Q+'edm_plate1a_4part/r3_05_placed.stl'),
 (R+'r3_05_y_left_riser_bridge_x1.stl', Q+'edm_plate1_9part/r3_05_placed.stl'),
 (R+'r3_05_y_left_riser_bridge_x1.stl', Q+'edm_plate1_preview/r3_05_placed.stl'),
 (R+'_archive/r3_05_y_left_riser_bridge_x1_rev35f_pre_rev36.stl', Q+'edm_plate1a_4part/r3_05_placed.stl'),
 (R+'r3_06_y_right_roller_yoke_riser_bridge_x1.stl', Q+'edm_plate1a_4part/r3_06_placed.stl'),
 (R+'r3_05b_y_nut_tower_x1.stl', Q+'edm_plate1a_4part/r3_05b_placed.stl'),
 (R+'r3_08e_x_nut_tower_x1.stl', Q+'edm_plate1a_4part/r3_08e_placed.stl'),
 (R+'r3_05b_y_nut_tower_x1.stl', Q+'edm_plate1_9part/r3_05b_placed.stl'),
]
for a,b in pairs:
    A=trimesh.load(a); Bm=trimesh.load(b)
    print(a.split('/')[-1], 'vs', '/'.join(b.split('/')[-2:]), 'vols', round(A.volume,1), round(Bm.volume,1), match(A,Bm))
