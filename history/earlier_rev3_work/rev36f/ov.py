import sys, numpy as np, trimesh
R='project files'
sys.path.insert(0,R)
import scene_rev3 as S, build_rev3 as B
sc=S.build()
def tm(n): return B.to_tm(sc[n].man)
p05, p05b = tm('p05'), tm('p05b')
inter = trimesh.boolean.intersection([p05,p05b], engine='manifold')
print('p05 ^ p05b volume', inter.volume)
# bolt cylinders through foot holes
from r3_lib import cyl_z
for x in (280.0, 300.0):
    b = B.to_tm(cyl_z(3.0, 30, 50, x, 148.75))
    print('bolt', x, 'in p05', trimesh.boolean.intersection([b,p05],engine='manifold').volume, 'in p05b', trimesh.boolean.intersection([b,p05b],engine='manifold').volume)
# distance between hole axes: sample
print('p05b bounds', p05b.bounds)
# check contact area between foot bottom and saddle top
