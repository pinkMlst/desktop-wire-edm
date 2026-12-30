import sys
sys.path.insert(0, 'project files')
import build_rev3 as B, numpy as np
from r3_lib import *
m = B.build_07()
def span_y(x, z, y0=98.0, y1=117.0):
    ys = np.arange(y0, y1, 0.05)
    empty = [y for y in ys if (m ^ box(x, x+0.05, y, y+0.04, z, z+0.04)).volume() < 1e-6]
    return (round(min(empty),2), round(max(empty)+0.04,2), round(max(empty)+0.04-min(empty),2)) if empty else None
def span_x(y, z, x0=55.0, x1=78.0):
    xs = np.arange(x0, x1, 0.05)
    empty = [x for x in xs if (m ^ box(x, x+0.04, y, y+0.05, z, z+0.04)).volume() < 1e-6]
    return (round(min(empty),2), round(max(empty)+0.04,2), round(max(empty)+0.04-min(empty),2)) if empty else None
print('front slot at X 80 (mid, not pocket):')
for z in (33.5, 34.5, 35.0, 37.0, 38.8, 39.2, 40.5):
    print('  Z', z, span_y(80.0, z))
print('front slot at X 98 (pocket end hi 91.3..102.5):')
for z in (37.0, 40.5):
    print('  Z', z, span_y(98.0, z))
print('left side slot at Y 136 (mid):')
for z in (33.5, 34.5, 37.0, 40.5):
    print('  Z', z, span_x(136.0, z))
print('left side slot at Y 125 (pocket):')
for z in (37.0, 40.5):
    print('  Z', z, span_x(125.0, z))
print('right side slot at Y 136:')
for z in (37.0, 40.5):
    xs = np.arange(222, 245, 0.05)
    empty = [x for x in xs if (m ^ box(x, x+0.04, 136, 136.05, z, z+0.04)).volume() < 1e-6]
    print('  Z', z, round(min(empty),2), round(max(empty)+0.04,2))
# vertical profile
print('vertical: front slot floor/channel/lip at X80, Y107.35 and Y103.0')
for y in (107.35, 103.0):
    zs = np.arange(32.9, 41.1, 0.05)
    row = ''.join('#' if (m ^ box(80, 80.05, y, y+0.04, z, z+0.04)).volume() > 1e-6 else '.' for z in zs)
    print('  Y', y, row)
