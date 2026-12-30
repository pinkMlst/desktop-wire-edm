import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S, build_rev3 as B
from r3_lib import *
import numpy as np
sc = S.build('plate')
names=[n for n in sc if not n.startswith('_')]
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        y, z = TK_Y+dy, TK_Z+dz
        out=[]
        for d in (4.3, 7.0, 7.6, 8.4, 9.0):
            c = cyl_x(d, 139.61, 220.0, y, z); o=[]
            for n in names:
                v=(c ^ sc[n].man).volume()
                if v>0.01: o.append((n, round(v,2)))
            out.append((d,o))
        print('hole Y %.1f Z %.1f'%(y,z), out)
# p09 slot integrity: wall between scallop and nut slot
m = B.build_09()
def solid(x,y,z): return (m ^ box(x,x+0.03,y,y+0.03,z,z+0.03)).volume()>1e-7
ys = np.arange(283.5, 292, 0.05)
print('p09 at X150 Z139 along Y:', ''.join('#' if solid(150,y,139) else '.' for y in ys))
zs = np.arange(139, 150, 0.05)
print('p09 at X150 Y286.0 along Z:', ''.join('#' if solid(150,286.0,z) else '.' for z in zs))
print('p09 at X150 Y287.5 along Z:', ''.join('#' if solid(150,287.5,z) else '.' for z in zs))
