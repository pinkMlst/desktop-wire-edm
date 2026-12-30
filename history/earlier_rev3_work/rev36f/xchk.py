import sys, numpy as np, trimesh
R='project files'
sys.path.insert(0,R)
import scene_rev3 as S, build_rev3 as B
from r3_lib import cyl_z, cyl_x
sc=S.build()
def tm(n): return B.to_tm(sc[n].man)
p08, p08e = tm('p08'), tm('p08e')
print('p08 ^ p08e', trimesh.boolean.intersection([p08,p08e],engine='manifold').volume)
for y in (320.0, 340.0):
    b = B.to_tm(cyl_z(3.0, 160, 172, 160.0, y))
    print('foot bolt', y, 'in p08', trimesh.boolean.intersection([b,p08],engine='manifold').volume, 'in p08e', trimesh.boolean.intersection([b,p08e],engine='manifold').volume)
# flange bolts
for yy,zz in ((330.0,181.0),(322.0,173.0),(338.0,173.0)):
    b = B.to_tm(cyl_x(3.0, 165, 173, yy, zz))
    print('flange', yy, zz, 'in p08e', round(trimesh.boolean.intersection([b,p08e],engine='manifold').volume,2))
# screw axis
s = B.to_tm(cyl_x(8.0, 150, 180, 330.0, 173.0))
print('screw in p08e', trimesh.boolean.intersection([s,p08e],engine='manifold').volume)
print('p08e bounds', np.round(p08e.bounds,2).tolist(), 'p08 bounds', np.round(p08.bounds,2).tolist())
# Y flange
p05b=tm('p05b')
for xx,zz in ((290.0,53.0),(282.0,45.0),(298.0,45.0)):
    b = B.to_tm(cyl_z(0.1,0,1,0,0))
from r3_lib import cyl_y
for xx,zz in ((290.0,53.0),(282.0,45.0),(298.0,45.0)):
    b = B.to_tm(cyl_y(3.0, 136, 143, xx, zz))
    print('Y flange', xx, zz, 'in p05b', round(trimesh.boolean.intersection([b,p05b],engine='manifold').volume,2))
s = B.to_tm(cyl_y(8.0, 130, 160, 290.0, 45.0))
print('Y screw in p05b', trimesh.boolean.intersection([s,p05b],engine='manifold').volume)
print('scene keys fasteners', [k for k in sc if 'bolt' in k.lower() or 'nbolt' in k.lower()][:40])
