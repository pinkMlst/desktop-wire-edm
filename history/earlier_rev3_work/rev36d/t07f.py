import sys
sys.path.insert(0, 'project files')
import build_rev3 as B, numpy as np
from r3_lib import *
m = B.build_07()
def solid(x, y, z):
    return (m ^ box(x, x+0.03, y, y+0.03, z, z+0.03)).volume() > 1e-7
def opening(fixed_axis, fixed, z, a0, a1, step=0.02):
    """opening width along the variable axis, scanning outward from centre until solid, staying inside part"""
    c = 0.5*(a0+a1)
    lo = c
    while lo > a0 and not solid(*( (lo, fixed, z) if fixed_axis=='y' else (fixed, lo, z))): lo -= step
    hi = c
    while hi < a1 and not solid(*( (hi, fixed, z) if fixed_axis=='y' else (fixed, hi, z))): hi += step
    return round(lo+step,2), round(hi,2), round(hi-lo-step,2)
yt = YT_NOM
fc = yt + 8.6
print('front slot centre', fc)
for x in (75.0, 80.0, 120.0, 170.0, 225.0):
    print(' front X', x, 'channel Z37', opening('y', x, 37.0, fc, fc), 'mouth Z40.2', opening('y', x, 40.2, fc, fc))
for x, lab in ((97.0,'slot1 pocket'), (110.0,'slot2 pocket'), (156.0,'slot3 pocket'), (201.0,'slot4 pocket')):
    print(' ', lab, 'X', x, 'mouth Z40.2', opening('y', x, 40.2, fc, fc), 'channel Z37', opening('y', x, 37.0, fc, fc))
for xc, xo, xi in ((B.SIDE_SLOT_X[0], 56.2, 76.3), (B.SIDE_SLOT_X[1], 243.8, 223.7)):
    for y in (136.0, 160.0):
        print(' side xc', xc, 'Y', y, 'channel', opening('x', y, 37.0, xc, xc), 'mouth', opening('x', y, 40.2, xc, xc))
    for y in (125.0, 153.0):
        print(' side pocket xc', xc, 'Y', y, 'mouth', opening('x', y, 40.2, xc, xc))
# walls
print('front outer wall', round(opening('y', 80.0, 37.0, fc, fc)[0] - yt, 2), 'front inner wall', round(yt + B.FRONT_BAR_T_36D - opening('y', 80.0, 37.0, fc, fc)[1], 2))
l = opening('x', 136.0, 37.0, B.SIDE_SLOT_X[0], B.SIDE_SLOT_X[0])
print('left side outer wall', round(l[0]-TB_X0,2), 'inner wall', round(TB_X0 + B.SIDE_BAR_W_36D - l[1], 2))
r = opening('x', 136.0, 37.0, B.SIDE_SLOT_X[1], B.SIDE_SLOT_X[1])
print('right side inner wall', round(r[0] - (TB_X1 - B.SIDE_BAR_W_36D),2), 'outer wall', round(TB_X1 - r[1],2))
# vertical
for (x,y,lab) in ((80, fc, 'front centre'), (80, fc-4.5, 'front lip'), (80, yt+0.5, 'front outer edge'), (B.SIDE_SLOT_X[0], 136, 'side centre'), (B.SIDE_SLOT_X[0]+4.5, 136, 'side lip')):
    zs = np.arange(32.95, 41.05, 0.05)
    row = ''.join('#' if solid(x, y, z) else '.' for z in zs)
    print(lab, row)
