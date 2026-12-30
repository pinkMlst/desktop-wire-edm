import sys
sys.path.insert(0, 'project files')
import build_rev3 as B, scene_rev3 as S
from r3_lib import *
import numpy as np
m = B.build_08()
def solid(x,y,z): return (m ^ box(x,x+0.03,y,y+0.03,z,z+0.03)).volume()>1e-7
for zz in (144.0, 182.0):
    xs = np.arange(160, 174.5, 0.1)
    print('Z', zz, 'Y296 X160..174.5:', ''.join('#' if solid(x,296.0,zz) else '.' for x in xs))
    ys = np.arange(292, 300, 0.1)
    print('   X167 Y292..300 at Z', zz, ''.join('#' if solid(167.0,y,zz) else '.' for y in ys))
    print('   X167 Y292..300 at Z', zz+2.0, ''.join('#' if solid(167.0,y,zz+2.0) else '.' for y in ys))
    zs = np.arange(zz-5, zz+5, 0.1)
    print('   X170 Y296 Z+-5:', ''.join('#' if solid(170.0,296.0,z) else '.' for z in zs))
sc = S.build('plate')
for i in (0,1):
    v = sc['clamp%d'%i].man ^ sc['cscrew%d'%i].man
    print('clamp/cscrew', i, np.round(v.bounding_box(),2), round(v.volume(),2))
    print(' clamp bb', np.round(sc['clamp%d'%i].man.bounding_box(),2), 'screw bb', np.round(sc['cscrew%d'%i].man.bounding_box(),2))
