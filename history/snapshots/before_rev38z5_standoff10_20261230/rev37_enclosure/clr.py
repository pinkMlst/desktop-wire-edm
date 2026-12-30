import sys
sys.path.insert(0,'project files'); sys.path.insert(0,'project files')
import numpy as np, trimesh, math
import enclosure37_unified as E, boards
from r3_lib import *

def hex_y(af, y0, y1, x, z):
    R = af / math.sqrt(3.0)
    pts = [(x + R*math.cos(math.radians(30+60*i)), z + R*math.sin(math.radians(30+60*i))) for i in range(6)]
    return prism_xz(pts, y0, y1)

def ring_terminal(x, z, y_face, direction=+1, angle_deg=0.0, od=6.6, barrel_len=7.0, barrel_w=4.2):
    """0.88 mm ring lug lying flat on a Y-normal seat; barrel points along angle_deg in XZ (0 = +X)."""
    t = E.TERM_T
    y0, y1 = (y_face, y_face + t) if direction > 0 else (y_face - t, y_face)
    ring = cyl_y(od, y0, y1, x, z, 32) - cyl_y(3.2, y0-0.1, y1+0.1, x, z, 24)
    a = math.radians(angle_deg)
    L = barrel_len
    cx, cz = math.cos(a), math.sin(a)
    # barrel as box from ring edge outward
    b = box(0, L, y0, y1, -barrel_w/2, barrel_w/2)
    b = b.rotate([0, -angle_deg, 0])  # rotate about Y
    b = b.translate([x + cx*od/2*0.6, y0*0 + 0, z + cz*od/2*0.6])
    return ring + b

def bus_hw(bolt_len=10.0, n_terms=4, angles=None):
    """returns dict of manifolds: bolts, nuts, terminals"""
    out = {}
    seat = E.BUS_HEAD_SEAT
    tip = E.bus_tip(bolt_len)
    face = E.BUS_BOSS_FACE
    for i, (nm, z) in enumerate(E.BUS_POSTS):
        head = cyl_y(5.5, seat, seat + 3.0, E.BUS_X, z, 32)
        shank = cyl_y(3.0, tip, seat, E.BUS_X, z, 24)
        out['bolt_' + nm] = head + shank
        # terminals stacked from boss face inward
        terms = None
        for k in range(n_terms):
            yf = face - k * E.TERM_T
            ang = 0.0 if angles is None else angles[k % len(angles)]
            t = ring_terminal(E.BUS_X, z, yf, direction=-1, angle_deg=ang)
            terms = t if terms is None else terms + t
        out['terms_' + nm] = terms
        ny1 = face - n_terms * E.TERM_T
        nut = hex_y(5.5, ny1 - E.NUT_T, ny1, E.BUS_X, z) - cyl_y(2.5, ny1 - E.NUT_T - 0.1, ny1 + 0.1, E.BUS_X, z, 20)
        out['nut_' + nm] = nut
    return out

if __name__ == '__main__':
    base = E.build_base(); lid = E.build_lid()
    print('boss face', E.BUS_BOSS_FACE, 'head seat', E.BUS_HEAD_SEAT, 'tip10', E.bus_tip(10), 'tip12', E.bus_tip(12))
    print('lid ^ base vol', round((lid ^ base).volume(), 4))
    # lip vs bosses: intersection of lid with base already covers
    bd = boards.all_boards()
    logic = [(n, from_tm(m)) for n, m, c in bd['logic']]
    allb = [(n, from_tm(m)) for k in bd for n, m, c in bd[k]]
    for bl in (10.0, 12.0):
        hw = bus_hw(bl, 4, angles=[0, 60, 120, 180, 240, 300])
        for hn, hm in hw.items():
            bb = hm.bounding_box()
            print(f'bolt {bl} {hn} bbox', np.round(bb, 2).tolist(), 'vol', round(hm.volume(), 1))
            v = (hm ^ lid).volume(); vb = (hm ^ base).volume()
            print('    ^lid', round(v, 3), '^base', round(vb, 3))
            for n, m in allb:
                vv = (hm ^ m).volume()
                if vv > 1e-4: print('    HIT', n, round(vv, 3))
    # gaps: min distance from lid (incl busbar) to logic parts, and from hardware
    from scipy.spatial import cKDTree
    lidtm = to_tm(lid)
    lp = np.vstack([lidtm.sample(300000), lidtm.vertices])
    kd = cKDTree(lp)
    for n, m, c in bd['logic']:
        tm = m
        p = np.vstack([tm.sample(40000), tm.vertices])
        d, i = kd.query(p)
        j = int(np.argmin(d))
        print('lid-to', n, 'min dist', round(float(d[j]), 2), 'logic pt', np.round(p[j], 2), 'lid pt', np.round(lp[i[j]], 2))
    # Y gap only: for each logic vertex, is there lid material directly behind it? Use ray? simpler: max Y of logic vs min Y of lid features overlapping in XZ
    # divider and bosses separately
    div = box(E.BUS_DIV_X[0], E.BUS_DIV_X[1], E.BUS_DIV_TIP, E.RIM, E.BUS_DIV_Z - E.BUS_DIV_T/2, E.BUS_DIV_Z + E.BUS_DIV_T/2)
    for n, m, c in bd['logic']:
        mb = m.bounds
        db = np.array(div.bounding_box())
        # overlap in X and Z?
        ox = min(mb[1][0], db[3]) - max(mb[0][0], db[0])
        oz = min(mb[1][2], db[5]) - max(mb[0][2], db[2])
        if ox > 0 and oz > 0:
            print('divider over', n, 'logic max Y', round(mb[1][1], 2), 'gap', round(E.BUS_DIV_TIP - mb[1][1], 2))
    for nm, z in E.BUS_POSTS:
        for n, m, c in bd['logic']:
            mb = m.bounds
            ox = min(mb[1][0], E.BUS_X + 6) - max(mb[0][0], E.BUS_X - 6)
            oz = min(mb[1][2], z + 6) - max(mb[0][2], z - 6)
            if ox > 0 and oz > 0:
                print('boss', nm, 'over', n, 'logic max Y', round(mb[1][1], 2))
    # jumper notches
    print('JUMP A', E.JUMP, 'JUMP B', E.JUMP_B, 'RIM-12', E.RIM - 12)
    # notch void check: sample
    for nm, P, xs in (('A', E.JUMP, E.P_A), ('B', E.JUMP_B, E.P_B)):
        # measure empty region by intersecting partition slab with base
        slab = box(xs[0]+0.1, xs[1]-0.1, E.Y_IN, E.RIM, E.IZ0, E.IZ1)
        solid = slab ^ base
        void = slab - solid
        vt = to_tm(void)
        print('partition', nm, 'void bodies', vt.body_count, 'void bounds', vt.bounds.round(2).tolist(), 'void vol', round(vt.volume,1))
        for b in vt.split(only_watertight=False):
            print('   ', b.bounds.round(2).tolist(), round(b.volume,1))
