import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from matplotlib.path import Path
import scene_rev3 as sc, rev33_parts as R33
from r3_lib import *
S=sc.build("plate")
UE=R33.UE
x0,x1=UE.ac-UE.ia,UE.ac+UE.ia; y0,y1=UE.bc-UE.ib,UE.bc+UE.ib; z0,z1=UE.u0+R33.FL_,UE.rim
st=1.0
xs=np.arange(x0,x1,st)+st/2; ys=np.arange(y0,y1,st)+st/2; zs=np.arange(z0,z1,st)+st/2
PX,PY=np.meshgrid(xs,ys,indexing="ij")
pts=np.stack([PX.ravel(),PY.ravel()],1)
occ=np.zeros((len(xs),len(ys),len(zs)),bool)
for n,it in S.items():
    if n.startswith("_"): continue
    bb=it.man.bounding_box()
    if bb[0]>x1 or bb[3]<x0 or bb[1]>y1 or bb[4]<y0 or bb[2]>z1 or bb[5]<z0: continue
    tm=to_tm(it.man)
    for k,z in enumerate(zs):
        if z<bb[2] or z>bb[5]: continue
        s=tm.section([0,0,1],[0,0,z])
        if s is None: continue
        p2,T=s.to_planar()
        Ti=np.linalg.inv(T)
        q=np.c_[pts,np.zeros(len(pts)),np.ones(len(pts))]@Ti.T
        pts2=q[:,:2]
        for poly in p2.polygons_full:
            m=Path(np.array(poly.exterior.coords)).contains_points(pts2)
            for hole in poly.interiors:
                m &= ~Path(np.array(hole.coords)).contains_points(pts2)
            occ[:,:,k] |= m.reshape(PX.shape)
free=~occ
print("grid",free.shape,"free cm3",free.sum()/1000, flush=True)
np.save("_free_uno.npy",free); np.save("_axes_uno.npy",np.array([xs,ys,zs],dtype=object),allow_pickle=True)
def maxrect(mask):
    h=np.zeros(mask.shape[1],int); best=(0,None)
    for i in range(mask.shape[0]):
        h=np.where(mask[i],h+1,0)
        stack=[]
        for j in range(len(h)+1):
            cur=h[j] if j<len(h) else 0
            start=j
            while stack and stack[-1][1]>cur:
                s,hh=stack.pop()
                area=hh*(j-s)
                if area>best[0]: best=(area,(i-hh+1,i,s,j-1))
                start=s
            stack.append((start,cur))
    return best
res=[]
nz=len(zs)
for k0 in range(nz):
    for k1 in range(k0,nz):
        m=free[:,:,k0:k1+1].all(axis=2)
        a,r=maxrect(m)
        if r: res.append((a*(k1-k0+1),k0,k1,r))
res.sort(key=lambda t:-t[0])
seen=0
for vol,k0,k1,(i0,i1,j0,j1) in res:
    dx=(i1-i0+1); dy=(j1-j0+1); dz=(k1-k0+1)
    if min(dx,dy,dz)<8: continue
    print("box dims",[dx,dy,dz],"X",round(xs[i0]-.5,1),round(xs[i1]+.5,1),"Y",round(ys[j0]-.5,1),round(ys[j1]+.5,1),"Z",round(zs[k0]-.5,1),round(zs[k1]+.5,1),"vol cm3",round(vol/1000,1))
    seen+=1
    if seen>=15: break
