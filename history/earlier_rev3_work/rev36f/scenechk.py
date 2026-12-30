import sys, numpy as np
R='project files'
sys.path.insert(0,R)
import scene_rev3 as S
import build_rev3 as B
sc = S.build() if hasattr(S,'build') else S.scene()
for n in ('p05','p05b','p06','carY','railY','screwY','nutY_flange','p08','p08e','screwX','nutX_flange','carX'):
    if n in sc:
        it=sc[n]; tm=B.to_tm(it.man)
        print(n, np.round(tm.bounds,2).tolist(), getattr(it,'label',''))
