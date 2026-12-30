
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
def to_tm(man):
    m=man.to_mesh(); return trimesh.Trimesh(np.asarray(m.vert_properties)[:,:3], np.asarray(m.tri_verts), process=False)
def hexrgb(h):
    h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in (0,2,4)])
def render(ax, items, yaw, pitch, clip=None, lim=None, alpha=None, focus=None, rad=70):
    """items: list of (trimesh, '#hex', alpha)"""
    cy,sy,cp,sp=np.cos(yaw),np.sin(yaw),np.cos(pitch),np.sin(pitch)
    # view dir from camera at azimuth yaw, elevation pitch; screen x = right, y = up
    R=np.array([[ -sy, cy, 0],[ -cy*sp, -sy*sp, cp],[ cy*cp, sy*cp, sp]])   # rows: right, up, toward camera
    L=np.array([0.4,-0.5,0.8]); L/=np.linalg.norm(L)
    polys=[]; cols=[]; depth=[]
    for tmh,col,al in items:
        v=tmh.vertices@R.T; f=tmh.faces; n=tmh.face_normals@R.T
        t=v[f]; d=t[:,:,2].mean(1)
        vis=n[:,2]>-0.05
        sh=np.clip(np.abs(tmh.face_normals@L),0,1)*0.55+0.45
        c=hexrgb(col)
        for k in np.where(vis)[0]:
            polys.append(t[k,:,:2]); cols.append(np.append(np.clip(c*sh[k],0,1),al)); depth.append(d[k])
    o=np.argsort(depth)
    pc=PolyCollection([polys[i] for i in o], facecolors=[cols[i] for i in o], edgecolors=[np.append(cols[i][:3]*0.55,0.5) for i in o], linewidths=0.15)
    ax.add_collection(pc); ax.set_aspect("equal"); ax.autoscale_view()
    if focus is not None:
        fc=np.array(focus)@R.T; ax.set_xlim(fc[0]-rad,fc[0]+rad); ax.set_ylim(fc[1]-rad,fc[1]+rad)
    if lim: ax.set_xlim(lim[0]); ax.set_ylim(lim[1])
    ax.axis("off")
