
import numpy as np, trimesh, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
D="project files"
panels=[("11_power_board_box_base_x1.stl","Power base: exit comb (-X), vents (+X), ears (-Y)",-140,28,"#d9822b"),
        ("12_power_board_box_lid_x1.stl","Power lid (printed flat, lip up)",-50,38,"#e0b030"),
        ("13_logic_board_box_base_x1.stl","Logic base: USB cutout (-X), exit comb (-Y), ears (+Y)",-135,28,"#3f8fd2"),
        ("14_logic_board_box_lid_x1.stl","Logic lid (printed flat, lip up)",-50,38,"#5bb98c")]
fig=plt.figure(figsize=(16,15),dpi=110,facecolor="white")
for i,(f,t,az,el,col) in enumerate(panels):
    m=trimesh.load(D+f); ax=fig.add_subplot(2,2,i+1,projection="3d")
    tri=m.triangles; n=m.face_normals
    a=np.radians(az); e=np.radians(el)
    view=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)])
    L=np.array([0.4,-0.5,0.8]); L/=np.linalg.norm(L)
    L2=view  # headlight
    sh=0.18+0.55*np.clip(n@L,0,1)+0.30*np.clip(n@L2,0,1)
    base=np.array(matplotlib.colors.to_rgb(col))
    cols=np.clip(sh[:,None]*base[None,:]*1.15,0,1)
    keep=(n@view)>-0.05
    pc=Poly3DCollection(tri[keep],facecolors=cols[keep],edgecolors=cols[keep],linewidths=0.0,antialiased=False)
    ax.add_collection3d(pc)
    c=m.bounds.mean(0); r=(m.extents.max())/2*0.86
    ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(c[2]-r*0.9,c[2]+r*0.9)
    ax.set_box_aspect((1,1,0.9)); ax.view_init(elev=el,azim=az); ax.set_axis_off()
    ext=m.extents
    ax.set_title(f"{t}\n{f}\n{ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm | {m.volume/1000:.1f} cm3 | ~{m.volume/1000*1.04*0.55:.0f} g ABS",fontsize=11)
fig.suptitle("Wire EDM electronics housings: 5x7 cm perfboards, 2020-mounted, support-free ABS",fontsize=15)
plt.subplots_adjust(left=0,right=1,bottom=0,top=0.92,wspace=0,hspace=0.08)
fig.savefig(D+"wire_edm_housings_overview.png",facecolor="white")
