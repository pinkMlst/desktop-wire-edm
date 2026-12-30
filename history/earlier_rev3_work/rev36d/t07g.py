import sys
sys.path.insert(0, 'project files')
import build_rev3 as B, numpy as np
from r3_lib import *
m = B.build_07()
def solid(x, y, z):
    return (m ^ box(x, x+0.03, y, y+0.03, z, z+0.03)).volume() > 1e-7
def opening(axis, fixed, z, c, a0, a1, step=0.02):
    f = (lambda a: solid(a, fixed, z)) if axis == 'x' else (lambda a: solid(fixed, a, z))
    if not f(c): 
        lo = c
        while lo > a0 and not f(lo): lo -= step
        hi = c
        while hi < a1 and not f(hi): hi += step
        return round(lo + step, 2), round(hi, 2), round(hi - lo - step, 2)
    return 'solid at centre'
yt = YT_NOM
fc = yt + 8.6
for x in (75.0, 80.0, 120.0, 170.0, 225.0):
    print('front X', x, 'channel Z37', opening('y', x, 37.0, fc, 98.8, 115.9), 'mouth Z40.2', opening('y', x, 40.2, fc, 98.8, 115.9))
for x, lab in ((97.0,'slot1 pocket'), (110.0,'slot2 pocket'), (156.0,'slot3 pocket'), (201.0,'slot4 pocket')):
    print(' ', lab, 'X', x, 'mouth Z40.2', opening('y', x, 40.2, fc, 98.8, 115.9))
for xc in B.SIDE_SLOT_X:
    for y in (136.0, 160.0):
        print('side xc', xc, 'Y', y, 'channel', opening('x', y, 37.0, xc, 56.3, 243.7), 'mouth', opening('x', y, 40.2, xc, 56.3, 243.7))
    for y in (125.0, 153.0):
        print('side pocket xc', xc, 'Y', y, 'mouth', opening('x', y, 40.2, xc, 56.3, 243.7))
ch = opening('y', 80.0, 37.0, fc, 98.8, 115.9)
print('front outer wall', round(ch[0]-yt,2), 'front inner wall', round(yt + B.FRONT_BAR_T_36D - ch[1],2), 'front bar Y', yt, yt + B.FRONT_BAR_T_36D)
l = opening('x', 136.0, 37.0, B.SIDE_SLOT_X[0], 56.3, 243.7)
print('left side outer wall', round(l[0]-TB_X0,2), 'inner wall', round(TB_X0 + B.SIDE_BAR_W_36D - l[1],2), 'left bar X', TB_X0, TB_X0 + B.SIDE_BAR_W_36D)
r = opening('x', 136.0, 37.0, B.SIDE_SLOT_X[1], 56.3, 243.7)
print('right side inner wall', round(r[0]-(TB_X1 - B.SIDE_BAR_W_36D),2), 'outer wall', round(TB_X1-r[1],2), 'right bar X', TB_X1 - B.SIDE_BAR_W_36D, TB_X1)
for (x,y,lab) in ((80, fc, 'front centre'), (80, fc-4.5, 'front lip'), (B.SIDE_SLOT_X[0], 136, 'side centre'), (B.SIDE_SLOT_X[0]+4.5, 136, 'side lip')):
    zs = np.arange(33.0, 41.0, 0.1)
    runs=[]; prev=None
    for z in zs:
        s = solid(x, y, z)
        if s != prev: runs.append([('solid' if s else 'open'), round(z,2), round(z,2)]); prev = s
        else: runs[-1][2] = round(z+0.1,2)
    print(lab, runs)
# pocket length along slot
for (x0, x1), pe in zip(B.FRONT_SLOTS, B.FRONT_POCKET_ENDS):
    xs = np.arange(x0+0.1, x1-0.05, 0.1)
    pk = [x for x in xs if not solid(x, fc-4.5, 40.2)]
    print('front slot', (x0, x1), pe, 'pocket X', round(min(pk),1), round(max(pk)+0.1,1), 'len', round(max(pk)+0.1-min(pk),1))
for xc in B.SIDE_SLOT_X:
    for (y0, y1) in ((yt+22, yt+46), (yt+50, yt+74)):
        ys = np.arange(y0+0.1, y1-0.05, 0.1)
        pk = [y for y in ys if not solid(xc+4.5, y, 40.2)]
        print('side slot', xc, (round(y0,2), round(y1,2)), 'pocket Y', round(min(pk),2), round(max(pk)+0.1,2), 'len', round(max(pk)+0.1-min(pk),1))
