
import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
import scene_rev2 as sr
np.set_printoptions(precision=2, suppress=True)
S,p = sr.build()
for k in ['p03_Y','p04_Y','p05','p03_X','p04_X','p06','p07','p10','p13','p11','tank','tank_rim','tank_cradle','plate01_FL','plate01_up_R']:
    print(k, S[k].bounds.round(2).tolist())
rim = S['tank_rim'].tm
for xs in [165.0, 100.0]:
    sec = rim.section(plane_origin=[xs,0,0], plane_normal=[1,0,0])
    P,_ = sec.to_planar() if sec is not None else (None,None)
    print('X-section', xs, 'bounds', sec.bounds.round(2).tolist() if sec is not None else None)
# rim Y-Z sections at rear/front: sample polylines
sec = rim.section(plane_origin=[165,0,0], plane_normal=[1,0,0])
V = sec.vertices
for ylo,yhi in [(40,70),(235,265)]:
    m=(V[:,1]>ylo)&(V[:,1]<yhi)
    print('rim yz pts', ylo,yhi, np.unique(V[m][:,1:].round(1),axis=0).tolist())
sec = rim.section(plane_origin=[0,152,0], plane_normal=[0,1,0])
V = sec.vertices
for xlo,xhi in [(20,60),(270,310)]:
    m=(V[:,0]>xlo)&(V[:,0]<xhi)
    print('rim xz pts', xlo,xhi, np.unique(V[m][:,[0,2]].round(1),axis=0).tolist())
