import sys, numpy as np, trimesh
R='project files'
sys.path.insert(0,R)
import build_rev3 as B
eng = B.to_tm(B.build_05().mirror([1,0,0]).translate([300.0,0,0]))
stl = trimesh.load(R+'r3_05_y_left_riser_bridge_x1.stl')
# find rotation that maps eng to stl (print orientation)
Rm = np.eye(4); Rm[:3,:3] = np.array(B.ROT['yfront'], float)
e2 = eng.copy(); e2.apply_transform(Rm); e2.apply_translation(-e2.bounds[0])
print('eng rotated yfront bounds', np.round(e2.bounds,2).tolist(), 'stl', np.round(stl.bounds,2).tolist())
print('intersection', trimesh.boolean.intersection([e2,stl],engine='manifold').volume/stl.volume)
# map a point
def mp(p):
    q = Rm @ np.array([*p,1.0]); q = q[:3] - (eng.copy().apply_transform(Rm) or 0)
