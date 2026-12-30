import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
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
R="project files"; W="project files"
P1=[("03x  X motor mount",R+"r3_03x_x_motor_mount_x1.stl",1,"#e8590c","motor-plate face down"),
    ("03y  Y motor mount",R+"r3_03y_y_motor_mount_x1.stl",1,"#e8590c","motor-plate face down"),
    ("04  X 608ZZ end block",W+"04_608zz_end_block_x2.stl",1,"#1c7ed6","as stored"),
    ("04y  Y rear 608ZZ end block",R+"r3_04y_y_rear_end_block_trimmed_x1.stl",1,"#1c7ed6","rear face down"),
    ("05b  Y nut tower",R+"r3_05b_y_nut_tower_x1.stl",1,"#9c36b5","per-object brim"),
    ("08e  X nut tower",R+"r3_08e_x_nut_tower_x1.stl",1,"#9c36b5","per-object brim")]
P2=[("05  Y-left riser bridge",R+"r3_05_y_left_riser_bridge_x1.stl",1,"#e8590c","Y-front face down"),
    ("06  Y-right roller yoke riser",R+"r3_06_y_right_roller_yoke_riser_bridge_x1.stl",1,"#1c7ed6","Y-front face down"),
    ("08  X moving C-frame carriage",R+"r3_08_moving_c_frame_carriage_x1.stl",1,"#2f9e44","X-min face down")]
BED=300.0
def pack(items,gap,margin):
    # shelf pack, rows sorted by depth; items (name,w,d,qty)
    flat=[]
    for n,w,d,q in items:
        for k in range(q): flat.append((n+("" if q==1 else " #%d"%(k+1)),w,d))
    flat.sort(key=lambda t:-t[2])
    x=margin;y=margin;rh=0;out=[]
    for n,w,d in flat:
        if x+w>BED-margin: x=margin;y+=rh+gap;rh=0
        out.append((n,x,y,w,d)); x+=w+gap; rh=max(rh,d)
    ok=y+rh<=BED-margin
    return out,ok,y+rh+margin
def draw_bed(ax,items,col,title):
    pl,ok,ymax=pack(items,5.0,5.0)
    cmap={it[0]:c for it,c in zip(items,col)}
    ax.add_patch(plt.Rectangle((0,0),BED,BED,fc="#f1f3f5",ec="k",lw=2))
    for (n,x0,y0,w,d) in pl:
        base=n.split(" #")[0]; c=cmap[base]
        ax.add_patch(plt.Rectangle((x0,y0),w,d,fc=c,ec="k",alpha=.9))
        ax.text(x0+w/2,y0+d/2,n.split()[0]+("" if w<25 else "\n%.0fx%.0f"%(w,d)),ha="center",va="center",fontsize=8 if w<40 else 12,color="w",fontweight="bold")
    ax.set_xlim(-8,BED+8);ax.set_ylim(-8,BED+8);ax.set_aspect("equal");ax.axis("on");ax.set_xticks([0,100,200,300]);ax.set_yticks([0,100,200,300]);ax.tick_params(labelsize=12)
    ax.set_title(title+": "+("FITS" if ok else "NO FIT")+"\n(5 mm gaps, %.0f of 300 mm Y)"%ymax,fontsize=17,fontweight="bold")
    return pl,ok
def panel(ax,spec,idx):
    name,path,q,col,note=spec
    m=trimesh.load(path); e=m.bounds[1]-m.bounds[0]; m.apply_translation(-m.bounds[0])
    c=e/2; rad=(float(np.linalg.norm(e))+14)*0.58
    bed=trimesh.creation.box(extents=[e[0]+16,e[1]+16,1.5]); bed.apply_translation([e[0]/2,e[1]/2,-0.75])
    render(ax,[(bed,"#adb5bd",1.0),(m,col,1.0)],-0.75,0.5,focus=tuple(c),rad=rad)
    ax.set_title("%s  |  qty %d"%(name,q),fontsize=19,fontweight="bold",pad=4)
    ax.text(0.5,-0.03,"%.1f x %.1f x %.1f mm   %.1f cm3\n%s"%(e[0],e[1],e[2],m.volume/1000,note),transform=ax.transAxes,ha="center",va="top",fontsize=15)
    return e
def make(P,out,ncols,nrows,title,figsize,extra):
    fig,axs=plt.subplots(nrows,ncols,figsize=figsize); axs=axs.ravel()
    ext=[]
    for ax,spec in zip(axs,P): ext.append(panel(ax,spec,0))
    items=[(s[0],e[0],e[1],s[2]) for s,e in zip(P,ext)]
    cols=[s[3] for s in P]
    pl,ok=draw_bed(axs[len(P)],items,cols,extra)
    for ax in axs[len(P)+1:]: ax.axis("off")
    fig.suptitle(title,fontsize=24,fontweight="bold")
    plt.tight_layout(rect=(0,0,1,0.965),h_pad=5.5); plt.savefig(out,dpi=80); print(out,ok)
make(P1,R+"plate1_isos.png",2,4,"PLATE 1: 6 STLs, 6 pieces (T-plates already printed)",(13,22),"Plate 1 bed")
make(P2,R+"plate2_isos.png",2,2,"PLATE 2: 3 big parts",(13,13),"Plate 2 bed")
