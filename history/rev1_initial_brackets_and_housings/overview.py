import trimesh, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
items=[
("01_2020_corner_plate_x8.stl","01  2020 L corner plate","Qty 6 (8 with spares)",(35,-55)),
("02_2020_t_plate_x6.stl","02  2020 T-joining plate","Qty 4 (6 with spares)",(35,-55)),
("03_nema17_2020_mount_x2.stl","03  NEMA 17 2020 mount","Qty 2",(22,-125)),
("04_608zz_end_block_x2.stl","04  608-ZZ end block","Qty 2",(22,-55)),
("05_tr8x2_nut_carrier_x2.stl","05  Tr8x2 nut carrier","Qty 2",(22,-125)),
("06_y_to_x_gantry_riser_95mm_x1.stl","06  Y-to-X riser 95 mm","Qty 1",(25,-60)),
("07_workpiece_arm_clamp_x1.stl","07  Workpiece arm clamp","Qty 1",(35,-60)),
("08_upper_mk8_nozzle_holder_x1.stl","08  Upper MK8 nozzle holder","Qty 1",(35,-60)),
("09_lower_ceramic_bearing_guide_x1.stl","09  Lower ceramic bearing guide","Qty 1",(22,-60)),
("10_worm_motor_2020_mount_x1.stl","10  Worm motor 2020 mount","Qty 1",(40,-60)),
]
fig=plt.figure(figsize=(26,11.5), facecolor='white')
fig.suptitle("Wire EDM printed bracket set (as exported, Z=0 on build plate)", fontsize=20, y=0.98)
for i,(f,name,q,view) in enumerate(items):
    m=trimesh.load(f)
    ax=fig.add_subplot(2,5,i+1,projection='3d')
    n=m.face_normals
    light=np.array([0.3,-0.5,0.8]); light/=np.linalg.norm(light)
    fill=np.array([-0.6,0.5,0.3]); fill/=np.linalg.norm(fill)
    sh=0.30+0.55*np.clip(n@light,0,1)+0.15*np.clip(n@fill,0,1)
    base=np.array([0.20,0.50,0.78])
    cols=np.clip(sh[:,None]*base[None,:]+0.08,0,1)
    cols=np.concatenate([cols,np.ones((len(cols),1))],axis=1)
    ax.add_collection3d(Poly3DCollection(m.triangles,facecolor=cols,edgecolor=(0,0,0,0.10),linewidth=0.12))
    b=m.bounds; c=b.mean(0); r=(b[1]-b[0]).max()/2*1.02
    ax.set_xlim(c[0]-r,c[0]+r); ax.set_ylim(c[1]-r,c[1]+r); ax.set_zlim(0 if c[2]-r<0 else c[2]-r, (0 if c[2]-r<0 else c[2]-r)+2*r)
    ax.set_box_aspect((1,1,1)); ax.view_init(*view)
    ax.set_axis_off()
    e=m.extents
    ax.set_title(f"{name}\n{q}   |   {e[0]:.0f} x {e[1]:.0f} x {e[2]:.0f} mm", fontsize=14, pad=-2)
plt.subplots_adjust(left=0.01,right=0.99,top=0.90,bottom=0.01,wspace=0.02,hspace=0.12)
plt.savefig('wire_edm_brackets_overview.png',dpi=110,facecolor='white')
