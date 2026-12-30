import sys; sys.path.insert(0,'project files')
from common import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
def load_eng(p, printed=True):
    m = trimesh.load(p)
    if printed:
        v = m.vertices
        e = np.c_[v[:,0]+126.0, 292.0-v[:,2], v[:,1]+188.0]
        m = trimesh.Trimesh(e, m.faces.copy(), process=False)
        if m.volume < 0: m.invert()
    return m
pr = trimesh.load('_rev36e/proto2.stl')  # engineering already
cur = load_eng('r3_08d_upper_arm_x1.stl')
print('proto bounds', pr.bounds.round(2).tolist(), 'cur', cur.bounds.round(2).tolist())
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
fig, axs = plt.subplots(2, 4, figsize=(20, 10), facecolor='white')
for ax, y in zip(axs.flat, [189, 196, 203, 210, 240, 270, 285, 287.5, 291.9]):
    pass
ys = [189, 196, 203, 210, 240, 270, 287.5, 291.9]
for ax, y in zip(axs.flat, ys):
    for mm, c in ((cur, '0.6'), (pr, 'b')):
        for ext, holes in polys(mm, [0,y,0], [0,1,0]):
            ax.plot(ext[:,0], ext[:,2], c, lw=1)
            for h in holes: ax.plot(h[:,0], h[:,2], 'r', lw=1)
    ax.set_title(f'Y={y}'); ax.set_aspect('equal'); ax.grid(True)
plt.tight_layout(); plt.savefig('_rev36e/proto_sect.png', dpi=75)
