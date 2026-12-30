import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
from scipy.spatial import cKDTree
import enclosure37_unified as E
import scene_rev3 as S
from r3_lib import *
enc=E.build_base()+E.build_lid()
pe=np.vstack([to_tm(enc).sample(200000), to_tm(enc).vertices]); kd=cKDTree(pe)
sc=S.build()
for n in ('p08','carX','railX'):
    it=sc[n]
    for dx in (np.linspace(-70,70,15) if it.grp=='x' else [0]):
        m=it.man.translate([float(dx),0,0])
        p=np.vstack([to_tm(m).sample(60000), to_tm(m).vertices])
        d,i=kd.query(p)
        j=int(np.argmin(d))
        print(n, round(float(dx),1), 'dist', round(float(d[j]),2), 'part pt', np.round(p[j],1), 'enc pt', np.round(pe[i[j]],1))
