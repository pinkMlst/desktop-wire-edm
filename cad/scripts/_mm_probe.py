
import sys
sys.path.insert(0,"project files")
import numpy as np, trimesh
import scene_rev3 as sc
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
S=sc.build("plate")
def tm(n):
    m=S[n].man.to_mesh(); return trimesh.Trimesh(np.asarray(m.vert_properties)[:,:3], np.asarray(m.tri_verts))
for nm in ("p03_Y","p03_X"):
    t=tm(nm); print(nm, t.bounds.round(1).tolist(), round(t.volume/1000,2),"cm3", t.is_watertight)
    # z-slices
    for z in np.linspace(t.bounds[0][2]+1, t.bounds[1][2]-1, 8):
        s=t.section(plane_origin=[0,0,z], plane_normal=[0,0,1])
        if s is None: continue
        print(' z',round(z,1), s.bounds.round(1).tolist() if s is not None else None)
fig,axs=plt.subplots(2,3,figsize=(18,11))
for r,(nm,items) in enumerate((("p03_Y",("bar_L","bar_F","plate01_FL","motY","railY","coupY","screwY")),("p03_X",("beam","railX","motX","coupX","p04_X","carX")))):
    t=tm(nm)
    for c,(ax_i,ax_j,lab) in enumerate(((0,1,"X-Y top"),(0,2,"X-Z front"),(1,2,"Y-Z side"))):
        ax=axs[r,c]
        for it in items:
            b=S[it].bb; ax.add_patch(plt.Rectangle((b[0][ax_i],b[0][ax_j]),b[1][ax_i]-b[0][ax_i],b[1][ax_j]-b[0][ax_j],fill=False,ec="#888",lw=1))
            ax.text(b[0][ax_i],b[0][ax_j],it,fontsize=6)
        v=t.vertices; f=t.faces
        ax.triplot(v[:,ax_i],v[:,ax_j],f,color="#d9480f",lw=0.15)
        ax.set_aspect("equal"); ax.set_title(nm+" "+lab); ax.autoscale()
plt.savefig("project files",dpi=80)
