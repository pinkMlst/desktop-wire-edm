import sys; sys.path.insert(0,'project files')
from common import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
def polys(mm, origin, normal):
    s = mm.section(plane_origin=origin, plane_normal=normal)
    if s is None: return []
    p2, T = s.to_2D()
    out=[]
    for pg in p2.polygons_full:
        def back(c):
            c=np.array(c); h=np.c_[c, np.zeros(len(c)), np.ones(len(c))]
            return (T@h.T).T[:, :3]
        out.append((back(pg.exterior.coords), [back(h.coords) for h in pg.interiors]))
    return out
fig, axs = plt.subplots(1, 3, figsize=(18, 6), facecolor='white')
for ax, y in zip(axs, [191.1, 194.0, 203.0]):
    for ext, holes in polys(cur, [0,y,0], [0,1,0]):
        ax.plot(ext[:,0], ext[:,2], 'b')
        ax.scatter(ext[:,0], ext[:,2], s=2, c='b')
    # nose ellipse
    th = np.linspace(0, np.pi, 200)
    ax.plot(150+12*np.cos(th), 188+17.15*np.sin(th), 'r--', label='nose ellipse')
    ax.set_aspect('equal'); ax.grid(True); ax.set_title(f'Y={y}'); ax.legend()
plt.tight_layout(); plt.savefig('_rev36e/nose_sect.png', dpi=80)
