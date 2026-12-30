import sys
sys.path.insert(0,'project files')
from ld114_clr import *
from scipy.spatial import cKDTree
bd = boards.all_boards()
logic = [(n, m) for n, m, c in bd['logic']]
for bl in (10.0, 12.0):
    hw = bus_hw(bl, 4, angles=[0, 45, 90, 135, 180, 225, 270, 315])
    for hn, hm in hw.items():
        hp = np.vstack([to_tm(hm).sample(30000), to_tm(hm).vertices])
        best = None
        for n, m in logic:
            p = np.vstack([m.sample(30000), m.vertices])
            d, i = cKDTree(hp).query(p)
            j = int(np.argmin(d))
            if best is None or d[j] < best[0]:
                best = (float(d[j]), n, p[j], hp[i[j]])
        print(f'M3x{int(bl)} {hn}: nearest logic {best[1]} dist {best[0]:.2f} logic pt {np.round(best[2],2)} hw pt {np.round(best[3],2)}')
    # hardware vs divider
    div = box(E.BUS_DIV_X[0], E.BUS_DIV_X[1], E.BUS_DIV_TIP, E.RIM, E.BUS_DIV_Z - E.BUS_DIV_T/2, E.BUS_DIV_Z + E.BUS_DIV_T/2)
    for hn, hm in hw.items():
        if 'terms' in hn:
            print('   ', hn, '^divider', round((hm ^ div).volume(),3), 'divider bbox', np.round(div.bounding_box(),2).tolist())

# axial Y clearance: stud tip vs logic parts whose XZ overlaps the stud/nut (dia ~6.4) and terminal fan (say dia 16)
for bl in (10.0, 12.0):
    tip = E.bus_tip(bl)
    for nm, z in E.BUS_POSTS:
        for rad, label in ((3.2, 'nut/stud'), (8.0, 'terminal fan')):
            ymax = -1; who = None
            for n, m in logic:
                mb = m.bounds
                # crude bbox overlap with circle bbox
                ox = min(mb[1][0], E.BUS_X+rad) - max(mb[0][0], E.BUS_X-rad)
                oz = min(mb[1][2], z+rad) - max(mb[0][2], z-rad)
                if ox > 0 and oz > 0 and mb[1][1] > ymax:
                    ymax = mb[1][1]; who = n
            print(f'M3x{int(bl)} {nm} tip {tip} vs {label}: tallest overlapping {who} Y {ymax:.2f} axial gap {tip-ymax:.2f}')

# base features near busbar: lid screw boss at (90,141.4)
base = E.build_base(); lid = E.build_lid()
print('lid^base', (lid ^ base).volume())
# check divider vs lip: lip occupies Y 379.4..381.4
# spacing checks
print('top post boss top Z', E.BUS_Z_12V + 6, 'lid screw boss bottom', 141.4 - 3.0, 'gap', 141.4-3.0-(E.BUS_Z_12V+6))
print('bottom post boss bottom Z', E.BUS_Z_GND - 6, 'inner bottom wall', E.IZ0, 'gap', (E.BUS_Z_GND-6)-E.IZ0)
print('boss left', E.BUS_X-6, 'left wall', E.IX0, 'gap', E.BUS_X-6-E.IX0)
print('boss right', E.BUS_X+6, 'partition A', E.P_A[0], 'gap', E.P_A[0]-(E.BUS_X+6))
print('divider X', E.BUS_DIV_X, 'tip', E.BUS_DIV_TIP, 'Z', E.BUS_DIV_Z)
print('nut outer face Y', E.BUS_BOSS_FACE - 4*E.TERM_T - E.NUT_T)
print('spare M3x10', E.bus_tip(10) and (E.BUS_BOSS_FACE - 4*E.TERM_T - E.NUT_T) - E.bus_tip(10))
print('spare M3x12', (E.BUS_BOSS_FACE - 4*E.TERM_T - E.NUT_T) - E.bus_tip(12))
print('5 terminals spare M3x10', (E.BUS_BOSS_FACE - 5*E.TERM_T - E.NUT_T) - E.bus_tip(10))
print('5 terminals spare M3x12', (E.BUS_BOSS_FACE - 5*E.TERM_T - E.NUT_T) - E.bus_tip(12))
