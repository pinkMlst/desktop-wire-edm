import sys, numpy as np, trimesh, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
sys.path.insert(0,'project files')
import scene_rev3 as S, build_rev3 as B
sc=S.build()
def tm(n): return B.to_tm(sc[n].man)

def shade(ax, mesh, color, alpha=1.0):
    tri=mesh.triangles
    nrm=mesh.face_normals
    light=np.array([0.4,-0.6,0.7]); light=light/np.linalg.norm(light)
    inten=np.clip(nrm@light, 0, 1)*0.55+0.45
    base=np.array(matplotlib.colors.to_rgb(color))
    cols=np.clip(inten[:,None]*base, 0, 1)
    pc=Poly3DCollection(tri, facecolor=cols, edgecolor=(0,0,0,0.08), linewidths=0.05, alpha=alpha)
    ax.add_collection3d(pc)

fig=plt.figure(figsize=(18,11), dpi=140)
fig.suptitle('Rev 3.6f  leadscrew nut brackets and M3 captive-nut slot coupon', fontsize=16, fontweight='bold')

# A: top view of Y carriage + bracket
ax=fig.add_subplot(2,3,1)
p05, p05b = tm('p05'), tm('p05b')
for m,c,lw in ((p05,'#d9480f',0.35),(p05b,'#1c7ed6',0.45)):
    for t in m.triangles:
        ax.plot([t[0,0],t[1,0],t[2,0],t[0,0]],[t[0,1],t[1,1],t[2,1],t[0,1]], color=c, lw=lw, alpha=0.7)
for x,y in ((280,148.75),(300,148.75)):
    ax.add_patch(Circle((x,y), 1.7, fill=False, ec='#d9480f', lw=1.6))
    ax.add_patch(Circle((x,y), 1.3, fill=False, ec='#1c7ed6', lw=1.4, ls='--'))
    ax.plot(x,y,'k+', ms=8)
ax.axvline(290, color='k', ls=':', lw=1)
ax.annotate('leadscrew axis X 290', xy=(290,136.2), xytext=(262,133.2), fontsize=8, arrowprops=dict(arrowstyle='->', lw=0.8))
ax.annotate('front MGN holes\nX 280 and 300, Y 148.75\ncarriage dia 3.4, bracket pilot dia 2.6\ncenters coincide, offset 0.00 mm', xy=(280,148.75), xytext=(238,160), fontsize=8, arrowprops=dict(arrowstyle='->', lw=0.8))
ax.set_aspect('equal'); ax.set_xlim(234,308); ax.set_ylim(131,186)
ax.set_xlabel('X (mm)'); ax.set_ylabel('Y (mm)')
ax.set_title('A. r3_05 (orange) + r3_05b (blue), top view', fontsize=11)
ax.grid(True, alpha=0.25)

# B: iso of Y assembly
ax=fig.add_subplot(2,3,2, projection='3d')
shade(ax, p05, '#e8590c', 0.55)
shade(ax, p05b, '#1c7ed6', 0.95)
shade(ax, tm('nutY_flange'), '#d9a441', 0.9)
shade(ax, tm('screwY'), '#868e96', 0.7)
ax.set_xlim(250,310); ax.set_ylim(120,185); ax.set_zlim(25,100)
ax.set_box_aspect((60,65,75))
ax.view_init(22,-55)
ax.set_xlabel('X'); ax.set_ylabel('Y'); ax.set_zlabel('Z')
ax.set_title('B. Printed r3_05 with r3_05b and T8 nut', fontsize=11)

# C: section showing bore on screw
ax=fig.add_subplot(2,3,3)
for n,c in (('p05','#d9480f'),('p05b','#1c7ed6'),('screwY','#495057'),('nutY_flange','#b8862f')):
    sec=tm(n).section(plane_origin=[286.0,0,0], plane_normal=[1,0,0])
    if sec is None: continue
    for ent in sec.discrete:
        ax.plot(ent[:,1], ent[:,2], color=c, lw=1.3)
ax.axhline(45, color='k', ls=':', lw=0.8)
ax.plot([148.75],[40.5],'o', color='#1c7ed6', ms=4)
ax.set_aspect('equal'); ax.set_xlim(128,186); ax.set_ylim(30,62)
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)')
ax.set_title('C. Section at X 286: bracket bore around screw axis Z 45', fontsize=11)
ax.grid(True, alpha=0.25)
ax.text(130, 58, 'bore centre X 290, Z 45\nfoot holes Y 148.75\nwall flush at Y 136.75', fontsize=8)

# D: X bracket top
ax=fig.add_subplot(2,3,4)
p08, p08e = tm('p08'), tm('p08e')
for m,c,lw in ((p08,'#e8590c',0.25),(p08e,'#1c7ed6',0.5)):
    for t in m.triangles:
        ax.plot([t[0,0],t[1,0],t[2,0],t[0,0]],[t[0,1],t[1,1],t[2,1],t[0,1]], color=c, lw=lw, alpha=0.65)
for y in (320.0, 340.0):
    ax.add_patch(Circle((160,y), 1.7, fill=False, ec='#d9480f', lw=1.5))
    ax.add_patch(Circle((160,y), 1.3, fill=False, ec='#1c7ed6', lw=1.3, ls='--'))
    ax.plot(160,y,'k+', ms=8)
ax.axhline(330, color='k', ls=':', lw=1)
ax.set_aspect('equal'); ax.set_xlim(122,178); ax.set_ylim(288,352)
ax.set_xlabel('X (mm)'); ax.set_ylabel('Y (mm)')
ax.set_title('D. r3_08e foot holes on r3_08, offset 0.00 mm', fontsize=11)
ax.grid(True, alpha=0.25)
ax.text(123, 290.5, 'foot holes X 160, Y 320 and 340\nscrew axis Y 330, Z 173', fontsize=8)

# E: coupon top height
ax=fig.add_subplot(2,3,5)
cp=trimesh.load('project files')
xs=np.linspace(0,76,608); ys=np.linspace(0,22,176)
X,Y=np.meshgrid(xs,ys)
orig=np.c_[X.ravel(), Y.ravel(), np.full(X.size, 20.0)]
dirs=np.tile([0.,0.,-1.], (len(orig),1))
loc, idx_ray, _ = cp.ray.intersects_location(orig, dirs, multiple_hits=False)
hit=np.full(X.size, np.nan); hit[idx_ray]=loc[:,2]
img=hit.reshape(X.shape)
ax.imshow(img, origin='lower', extent=[0,76,0,22], cmap='YlOrBr', vmin=7.2, vmax=8.05)
ax.set_aspect('equal')
ax.set_title('E. Coupon top: labels 5.9 to 6.3, dia 3.3 bores', fontsize=11)
ax.set_xlabel('X (mm)'); ax.set_ylabel('Y (mm)')

# F: coupon front, slot mouths
ax=fig.add_subplot(2,3,6)
shade_done=False
# draw front face edges
sec=cp.section(plane_origin=[0,1.5,0], plane_normal=[0,1,0])
p2,T=sec.to_2D()
for poly in p2.polygons_full:
    xs,ys=poly.exterior.xy
    pts=np.c_[xs,ys,np.zeros(len(xs)),np.ones(len(xs))]
    w=(T@pts.T).T
    ax.fill(w[:,0], w[:,2], color='#e0b15a', alpha=0.9)
    ax.plot(w[:,0], w[:,2], color='#5c3b00', lw=1.2)
    for ring in poly.interiors:
        xs,ys=ring.xy
        pts=np.c_[xs,ys,np.zeros(len(xs)),np.ones(len(xs))]
        w=(T@pts.T).T
        ax.fill(w[:,0], w[:,2], color='white')
        ax.plot(w[:,0], w[:,2], color='#5c3b00', lw=1.0)
ax.set_aspect('equal'); ax.set_xlim(-2,78); ax.set_ylim(-1,10)
ax.set_xlabel('X (mm)'); ax.set_ylabel('Z (mm)')
ax.set_title('F. Slot mouths, height 3.0 mm, widths 5.90 to 6.30', fontsize=11)
ax.grid(True, alpha=0.25)
for xc, lab, w in zip((9,23.5,38,52.5,67), ('5.9','6.0','6.1','6.2','6.3'), (5.90,6.00,6.10,6.20,6.30)):
    ax.text(xc, 8.6, lab, ha='center', fontsize=9, fontweight='bold')
    ax.annotate('', xy=(xc-w/2, 1.6), xytext=(xc+w/2, 1.6), arrowprops=dict(arrowstyle='<->', lw=0.7))

fig.tight_layout(rect=[0,0,1,0.96])
out='project files'
fig.savefig(out, dpi=140)
print(out)
