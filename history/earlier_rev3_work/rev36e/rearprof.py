from common import *
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
xs = np.round(np.arange(126.0, 174.01, 2.0),2)
print('xs', xs.tolist())
for y in [283, 284.1, 285, 286.1, 286.3, 287.5, 288.9, 289.1, 290.5, 291.9]:
    o = np.c_[xs, np.full(len(xs), y), np.full(len(xs), 260.0)]
    d = np.tile([0,0,-1.0], (len(xs),1))
    loc, ir, it = cur.ray.intersects_location(o, d, multiple_hits=False)
    out = np.full(len(xs), np.nan)
    for l, i in zip(loc, ir): out[i] = l[2]
    print(y, np.round(out,1).tolist())
# side surface height: for x near edge, the top
