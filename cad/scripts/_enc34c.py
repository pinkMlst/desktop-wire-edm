import sys; sys.path.insert(0,"project files")
import numpy as np
from scipy import ndimage
import scene_rev3 as sc, rev33_parts as R33
from r3_lib import *
S=sc.build("plate")
UE=R33.UE
x0,x1=UE.ac-UE.ia,UE.ac+UE.ia; y0,y1=UE.bc-UE.ib,UE.bc+UE.ib; z0,z1=UE.u0+R33.FL_,UE.rim
st=1.0
xs=np.arange(x0,x1,st)+st/2; ys=np.arange(y0,y1,st)+st/2; zs=np.arange(z0,z1,st)+st/2
X,Y,Z=np.meshgrid(xs,ys,zs,indexing="ij")
pts=np.stack([X.ravel(),Y.ravel(),Z.ravel()],1)
occ=np.zeros(len(pts),bool)
for n,it in S.items():
    if n.startswith("_"): continue
    bb=it.man.bounding_box()
    if bb[0]>x1 or bb[3]<x0 or bb[1]>y1 or bb[4]<y0 or bb[2]>z1 or bb[5]<z0: continue
    occ |= to_tm(it.man).contains(pts)
free=(~occ).reshape(X.shape)
print("grid",free.shape,"free cm3",free.sum()/1000)
# largest empty axis-aligned box via histogram method per z-range: brute over z ranges, 2D largest rectangle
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
        # also transpose to vary orientation
        a,r=maxrect(m)
        if r: res.append((a*(k1-k0+1),k0,k1,r))
res.sort(reverse=True)
seen=0
for vol,k0,k1,(i0,i1,j0,j1) in res[:400]:
    dx=(i1-i0+1); dy=(j1-j0+1); dz=(k1-k0+1)
    if min(dx,dy,dz)<8: continue
    print("box dims",[dx,dy,dz],"X",round(xs[i0]-.5,1),round(xs[i1]+.5,1),"Y",round(ys[j0]-.5,1),round(ys[j1]+.5,1),"Z",round(zs[k0]-.5,1),round(zs[k1]+.5,1),"vol cm3",round(vol/1000,1))
    seen+=1
    if seen>=12: break
