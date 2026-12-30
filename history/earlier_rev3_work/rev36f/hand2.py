import sys, numpy as np, trimesh, itertools
sys.path.insert(0,'project files')
import build_rev3 as B
R='project files'
def best_match(a, b):
    best=None
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1,-1),repeat=3):
            M=np.zeros((3,3))
            for i,p in enumerate(perm): M[i,p]=signs[i]
            t=b.copy(); T=np.eye(4); T[:3,:3]=M; t.apply_transform(T)
            t.apply_translation(a.bounds[0]-t.bounds[0])
            if np.max(np.abs(t.extents-a.extents))>0.05: continue
            v=trimesh.boolean.intersection([a,t],engine='manifold').volume/a.volume
            d=round(np.linalg.det(M))
            if best is None or v>best[0]: best=(v,d)
    return best
for nm,fn in (('05',B.build_05),('05b',B.build_05b),('06',B.build_06)):
    eng=B.to_tm(fn())
    stl=trimesh.load(R+{'05':'r3_05_y_left_riser_bridge_x1.stl','05b':'r3_05b_y_nut_tower_x1.stl','06':'r3_06_y_right_roller_yoke_riser_bridge_x1.stl'}[nm])
    print(nm, 'printed STL vs UNMIRRORED build fn: best', best_match(eng, stl), '(det -1 means printed is a mirror of the build function)')
    # also compare old pre-flip
