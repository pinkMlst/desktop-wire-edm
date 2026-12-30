
import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh, build_rev3 as B
m=trimesh.load('project files')
eng=B.to_tm(B.build_08c())
print('print bounds', m.bounds)
print('eng bounds', eng.bounds)
R=np.array(B.ROT['xface'], float)
print('R', R)
# print = R*eng - b0
# find b0
pe=(R @ eng.vertices.T).T
b0=pe.min(0)
print('b0', b0)
for p in ([11.,84.,0.],[11.,84.,9.6]):
    pr=np.array(p)+b0
    eg=R.T @ pr
    print('print', p, 'eng', np.round(eg,3))
