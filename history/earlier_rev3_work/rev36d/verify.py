import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S, build_rev3 as B
from r3_lib import *
import numpy as np, trimesh

print('=== STL checks (print orientation) ===')
for f, orient, fn in (('r3_07_stationary_u_table_x1.stl','flat',B.build_07),('r3_08_moving_c_frame_carriage_x1.stl','xface',B.build_08),('r3_10_worm_takeup_bracket_x1.stl','xface',B.build_10)):
    tm = trimesh.load(f)
    tb,_ = B._orient(to_tm(fn()), orient)
    same = abs(tm.volume - tb.volume) < 1.0
    nz = tm.face_normals[:,2]; zc = tm.triangles_center[:,2]
    steep = (nz < -0.715) & (zc > 0.15)
    print(f'{f}: wt {tm.is_watertight} winding {tm.is_winding_consistent} bodies {len(tm.split(only_watertight=False))} extents {np.round(tm.extents,2).tolist()} vol {tm.volume:.1f} matches build {same} overhangs {B.check_overhangs(tm)} steep_down_area {tm.area_faces[steep].sum():.1f}')

print('=== scene collisions ===')
for var in ('plate','small'):
    sc = S.build(var)
    alln = [n for n in sc if not n.startswith('_')]
    bad = 0; pairs = 0
    for i,a in enumerate(alln):
        for b in alln[i+1:]:
            if frozenset((a,b)) in S.MATED: continue
            ba, bb = sc[a].bb, sc[b].bb
            if (ba[1] < bb[0]).any() or (bb[1] < ba[0]).any(): continue
            pairs += 1
            v = (sc[a].man ^ sc[b].man).volume()
            if v > 0.01:
                bad += 1; print('  COLLISION', var, a, b, round(v,3))
    print(f'  variant {var}: {len(alln)} items, {pairs} bbox-overlap pairs, collisions {bad}')

sc = S.build('plate')
print('=== fasteners: r3_10 mount bolts + captive nuts ===')
F = {}
for i, zz in enumerate(B.TK_MOUNT_Z_36D):
    xx = B.TK_MOUNT_X_36D
    F['tk_bolt_%d' % i] = cyl_y(3.0, B.TK_FL_Y0, B.TK_FL_Y0 + 12.0, xx, zz) + cyl_y(5.5, B.TK_FL_Y0 - 3.0, B.TK_FL_Y0, xx, zz, 6)
    nut = B.hexprism_y(5.43, B.TK_SLOT_Y0_36D + 0.2, B.TK_SLOT_Y0_36D + 2.6, xx, zz)
    F['tk_nut_%d' % i] = nut - cyl_y(2.5, 290, 300, xx, zz)
# M4 gearbox bolts from +X: head in counterbore X 137.1..139.6? bolt goes into gearbox
names = [n for n in sc if not n.startswith('_')]
for fn_, fm in F.items():
    hits = []
    for n in names:
        bb = sc[n].man.bounding_box(); fb = fm.bounding_box()
        if bb[3] < fb[0] or bb[0] > fb[3] or bb[4] < fb[1] or bb[1] > fb[4] or bb[5] < fb[2] or bb[2] > fb[5]: continue
        v = (fm ^ sc[n].man).volume()
        if v > 0.01: hits.append((n, round(v,2)))
    print(' ', fn_, 'overlaps', hits, 'bbox', np.round(fm.bounding_box(),2))

print('=== M4 access corridors from +X (dia 8.4 head, 10 and 12 tool) ===')
p10 = B.build_10()
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        y, z = TK_Y+dy, TK_Z+dz
        res = []
        for d in (8.4, 10.0, 12.0):
            c = cyl_x(d, 139.61, 220.0, y, z)
            o = []
            for n in names:
                if n == 'p10': continue
                bb = sc[n].man.bounding_box()
                if bb[0] > 220 or bb[3] < 139.61 or bb[4] < y-d or bb[1] > y+d or bb[5] < z-d or bb[2] > z+d: continue
                v = (c ^ sc[n].man).volume()
                if v > 0.01: o.append((n, round(v,2)))
            v10 = (c ^ p10).volume()
            if v10 > 0.01: o.append(('p10', round(v10,2)))
            res.append((d, o))
        print('  hole Y %.1f Z %.1f:' % (y, z), res)
