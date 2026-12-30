from common import *
cur = eng('r3_08d_upper_arm_x1.stl')
pre = eng('_archive/r3_08d_upper_arm_x1_rev36b_pre_rev36c.stl')
print('cur bounds', cur.bounds.round(2).tolist(), 'pre', pre.bounds.round(2).tolist())
for y in list(np.arange(180, 292.0, 4))+[291.9]:
    row=[]
    for mm in (pre, cur):
        s = mm.section(plane_origin=[0,y,0], plane_normal=[0,1,0])
        if s is None: row.append(None); continue
        p = s.vertices
        c = p[np.abs(p[:,0]-150)<0.6]
        row.append((round(p[:,2].max(),2), round(c[:,2].max(),2) if len(c) else None, round(p[:,0].min(),1), round(p[:,0].max(),1)))
    print(round(y,1), 'pre(zmax, zcentre, xmin,xmax)=', row[0], ' cur=', row[1])
