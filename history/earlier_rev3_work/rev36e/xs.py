from common import *
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
for y in [182,185,187,189,191.1,194,196,200,203,206,210,214,222,240,250,270,285,285.5,287.5,290,291.9]:
    s = cur.section(plane_origin=[0,y,0], plane_normal=[0,1,0])
    p2, T = s.to_2D()
    polys = p2.polygons_full
    def back(c):
        c = np.array(c); h = np.c_[c, np.zeros(len(c)), np.ones(len(c))]
        return (T @ h.T).T[:, [0,2]]
    desc=[]
    for pg in polys:
        ext = back(pg.exterior.coords)
        holes = [back(h.coords) for h in pg.interiors]
        desc.append('ext x %.1f..%.1f z %.1f..%.1f' % (ext[:,0].min(), ext[:,0].max(), ext[:,1].min(), ext[:,1].max()) + ''.join(' | hole x %.2f..%.2f z %.2f..%.2f' % (h[:,0].min(), h[:,0].max(), h[:,1].min(), h[:,1].max()) for h in holes))
    print(y, '; '.join(desc))
