import sys; sys.path.insert(0,'project files')
from common import *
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
for y in [190.5, 191.1, 192, 194, 195.65, 196.9, 198, 200.1, 201, 203, 204.65, 205.9, 207]:
    d=[]
    for ext, holes in polys(cur, [0,y,0], [0,1,0]):
        # outline top samples
        pts = ext
        d.append('ext x %.2f..%.2f z %.2f..%.2f n%d'%(ext[:,0].min(),ext[:,0].max(),ext[:,2].min(),ext[:,2].max(), len(ext)) + ''.join(' | cav x %.2f..%.2f z %.2f..%.2f'%(h[:,0].min(),h[:,0].max(),h[:,2].min(),h[:,2].max()) for h in holes))
        # if slot open to side, cavity may be part of exterior. detect notches by looking at...
    print(y, '; '.join(d))
# side openings: section at z=193.4
print('plan at slot mid height')
for z in [193.4]:
    for ext, holes in polys(cur, [0,0,z], [0,0,1]):
        print(' z', z, 'x %.2f..%.2f y %.2f..%.2f'%(ext[:,0].min(),ext[:,0].max(),ext[:,1].min(),ext[:,1].max()), 'holes', len(holes))
        # print exterior points with x < 140 and y < 210
        e = ext[(ext[:,0] < 141) & (ext[:,1] < 210) & (ext[:,1] > 188)]
        e = e[np.argsort(e[:,1])]
        print(np.round(e[:,[0,1]],2).tolist())
