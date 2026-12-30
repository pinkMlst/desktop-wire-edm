from common import *
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
V = cur.vertices
# vertices that are interior in plan? group by rounded position, find cavities: vertices with z between 189 and 226 that are not on outer top
# Use horizontal sections
def sect(mm, origin, normal):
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
for z in [190, 193, 196, 199.5, 202, 206, 210, 216, 220, 223]:
    d=[]
    for ext, holes in sect(cur, [0,0,z], [0,0,1]):
        d.append('ext x %.1f..%.1f y %.1f..%.1f'%(ext[:,0].min(),ext[:,0].max(),ext[:,1].min(),ext[:,1].max()) + ''.join(' | hole x %.2f..%.2f y %.2f..%.2f'%(h[:,0].min(),h[:,0].max(),h[:,1].min(),h[:,1].max()) for h in holes))
    print('Z', z, '; '.join(d))
print('--- bottom / wire fan, section X=150')
for x in [150, 140, 160]:
    d=[]
    for ext, holes in sect(cur, [x,0,0], [1,0,0]):
        d.append('ext y %.1f..%.1f z %.1f..%.1f'%(ext[:,1].min(),ext[:,1].max(),ext[:,2].min(),ext[:,2].max()) + ''.join(' | hole y %.2f..%.2f z %.2f..%.2f'%(h[:,1].min(),h[:,1].max(),h[:,2].min(),h[:,2].max()) for h in holes))
    print('X', x, '; '.join(d))
