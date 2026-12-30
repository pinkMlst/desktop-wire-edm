import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
from scipy.spatial import cKDTree
import enclosure37_unified as E
import scene_rev3 as S
from r3_lib import *
enc=E.build_base()+E.build_lid()
sc=S.build()
eb=enc.bounding_box()
pts_e=np.vstack([to_tm(enc).sample(150000), to_tm(enc).vertices]); kd_e=cKDTree(pts_e)
res=[]
for n,it in sc.items():
    if n.startswith('_') or n in ('p11','p12','p13','p14','p15a','p15b') or n.startswith(('lb_','pb_','pico','tc4420','sense_div','uno_','shield_','a4988','bolts_br','tnuts_br')): continue
    dxs = [0] if it.grp=='' else (np.linspace(-70,70,29) if it.grp=='x' else [0])
    dys = [0] if it.grp!='y' else np.linspace(-53.75,53.75,9)
    best=1e9
    for dx in dxs:
        for dy in dys:
            m=it.man.translate([float(dx),float(dy),0]); b=m.bounding_box()
            gap=max(b[0]-eb[3], eb[0]-b[3], b[1]-eb[4], eb[1]-b[4], b[2]-eb[5], eb[2]-b[5])
            if gap>best or gap>25: continue
            p=to_tm(m).sample(20000)
            d1=kd_e.query(p)[0]
            d2=cKDTree(to_tm(m).sample(20000)).query(pts_e)[0]
            best=min(best,float(d1.min()),float(d2.min()))
    if best<25: res.append((round(best,2),n,it.grp))
for r in sorted(res): print(r)
