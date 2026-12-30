import sys, importlib.util
sys.path.insert(0, 'project files')
import scene_rev3 as S, build_rev3 as B
from r3_lib import *
import numpy as np
def coll(mod):
    out = {}
    for var in ('plate','small'):
        sc = mod.build(var)
        alln = [n for n in sc if not n.startswith('_')]
        for i,a in enumerate(alln):
            for b in alln[i+1:]:
                if frozenset((a,b)) in mod.MATED: continue
                ba, bb = sc[a].bb, sc[b].bb
                if (ba[1] < bb[0]).any() or (bb[1] < ba[0]).any(): continue
                v = (sc[a].man ^ sc[b].man).volume()
                if v > 0.01: out[(var,)+tuple(sorted((a,b)))] = round(v,3)
    return out
spec = importlib.util.spec_from_file_location('build_old', 'project files')
OB = importlib.util.module_from_spec(spec); spec.loader.exec_module(OB)
new = coll(S)
S.B = OB; S.B.FRONT_SLOT_YC = 7.0
old = coll(S)
S.B = B
print('old collisions', len(old), 'new', len(new))
print('NEW only:', {k: v for k, v in new.items() if k not in old})
print('GONE:', {k: v for k, v in old.items() if k not in new})
print('changed vol:', {k: (old[k], new[k]) for k in new if k in old and abs(old[k]-new[k]) > 0.01})
# M4 corridors on old geometry
sc = S.build('plate')
p10o = OB.build_10()
names = [n for n in sc if not n.startswith('_')]
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        y, z = TK_Y+dy, TK_Z+dz
        res=[]
        for d in (8.4, 12.0):
            c = cyl_x(d, 139.61, 220.0, y, z); o=[]
            for n in names:
                if n=='p10': continue
                v=(c ^ sc[n].man).volume()
                if v>0.01: o.append((n, round(v,2)))
            v10=(c ^ p10o).volume()
            if v10>0.01: o.append(('p10_old', round(v10,2)))
            res.append((d,o))
        print('OLD hole Y %.1f Z %.1f'%(y,z), res)
