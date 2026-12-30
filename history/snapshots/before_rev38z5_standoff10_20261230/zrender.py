import numpy as np, trimesh
def hexrgb(h): return np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])
def render(ax, items, yaw, pitch, focus, rad, M=1100, ss=2):
    N=M*ss
    cy,sy,cp,sp=np.cos(yaw),np.sin(yaw),np.cos(pitch),np.sin(pitch)
    Rm=np.array([[-sy,cy,0],[-cy*sp,-sy*sp,cp],[cy*cp,sy*cp,sp]])
    L=np.array([0.4,-0.5,0.8]); L/=np.linalg.norm(L)
    fc=np.array(focus)@Rm.T
    zb=np.full((N,N),-1e9); img=np.ones((N,N,3)); nb=np.zeros((N,N,3)); pid=np.zeros((N,N),dtype=np.int32)
    k0=1
    for tmh,col,al in items:
        v=tmh.vertices@Rm.T; px=(v[:,0]-(fc[0]-rad))/(2*rad)*N; py=N-(v[:,1]-(fc[1]-rad))/(2*rad)*N; w=v[:,2]
        fn=tmh.face_normals; sh=np.clip(np.abs(fn@L),0,1)*0.6+0.4; c=hexrgb(col)
        for fi,f in enumerate(tmh.faces):
            xs=px[f]; ys=py[f]
            x0=max(int(xs.min()),0); x1=min(int(xs.max())+1,N-1); y0=max(int(ys.min()),0); y1=min(int(ys.max())+1,N-1)
            if x1<=x0 or y1<=y0: continue
            den=(ys[1]-ys[2])*(xs[0]-xs[2])+(xs[2]-xs[1])*(ys[0]-ys[2])
            if abs(den)<1e-9: continue
            X,Y=np.meshgrid(np.arange(x0,x1+1)+0.5,np.arange(y0,y1+1)+0.5)
            l0=((ys[1]-ys[2])*(X-xs[2])+(xs[2]-xs[1])*(Y-ys[2]))/den
            l1=((ys[2]-ys[0])*(X-xs[2])+(xs[0]-xs[2])*(Y-ys[2]))/den
            l2=1-l0-l1
            ins=(l0>=-1e-6)&(l1>=-1e-6)&(l2>=-1e-6)
            if not ins.any(): continue
            z=l0*w[f[0]]+l1*w[f[1]]+l2*w[f[2]]
            sub=zb[y0:y1+1,x0:x1+1]; m=ins&(z>sub)
            if not m.any(): continue
            sub[m]=z[m]; img[y0:y1+1,x0:x1+1][m]=np.clip(c*sh[fi],0,1); nb[y0:y1+1,x0:x1+1][m]=fn[fi]; pid[y0:y1+1,x0:x1+1][m]=k0
        k0+=1
    # edge darkening: normal change or depth jump or object change
    edge=np.zeros((N,N),bool)
    for dy,dx in ((0,1),(1,0)):
        a1=nb[:N-dy,:N-dx]; a2=nb[dy:,dx:]
        p1=pid[:N-dy,:N-dx]; p2=pid[dy:,dx:]
        e=(((a1*a2).sum(2)<0.85)|(np.abs(zb[:N-dy,:N-dx]-zb[dy:,dx:])>rad*0.02)|(p1!=p2))&((p1>0)|(p2>0))
        edge[:N-dy,:N-dx]|=e
    img[edge]*=0.35
    img=img.reshape(M,ss,M,ss,3).mean((1,3))
    ax.imshow(img,interpolation="bilinear"); ax.axis("off")
    return lambda p: (((np.array(p)@Rm.T)[0]-(fc[0]-rad))/(2*rad)*M, M-((np.array(p)@Rm.T)[1]-(fc[1]-rad))/(2*rad)*M)
