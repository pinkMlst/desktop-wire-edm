from common import *
from scipy.spatial import cKDTree
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
V = cur.vertices
# slot boundary vertices: rear slots Y 286.2..289, and nose slots
rs = V[(V[:,1]>286.15)&(V[:,1]<289.05)&(V[:,2]>190.5)]
print('rear slot verts', len(rs))
for (z0,z1) in [(215.1,220.9),(203.1,208.9),(191.1,196.9)]:
    s = rs[(rs[:,2]>z0-0.05)&(rs[:,2]<z1+0.05)]
    for side, ss in (('L', s[s[:,0]<150]), ('R', s[s[:,0]>150])):
        print(z0, side, 'x %.2f..%.2f z %.2f..%.2f n %d'%(ss[:,0].min(), ss[:,0].max(), ss[:,2].min(), ss[:,2].max(), len(ss)))
ns = V[(V[:,2]>191.95)&(V[:,2]<199.05)&(V[:,1]>190)&(V[:,1]<207)]
print('nose slot/bore verts', len(ns))
for y in B_Y if False else [194.0, 203.0]:
    s = ns[np.abs(ns[:,1]-y)<3.0]
    for side, ss in (('L', s[s[:,0]<150]), ('R', s[s[:,0]>150])):
        print('nose', y, side, 'x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f n %d'%(ss[:,0].min(), ss[:,0].max(), ss[:,1].min(), ss[:,1].max(), ss[:,2].min(), ss[:,2].max(), len(ss)))
