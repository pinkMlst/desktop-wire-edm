from common import *
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
pre = eng('_archive/r3_08d_upper_arm_x1_rev36b_pre_rev36c.stl'); pre.apply_translation([0,0,188])
def top_profile(mm, y, xs):
    # ray down from z=240
    origins = np.c_[xs, np.full(len(xs), y), np.full(len(xs), 240.0)]
    dirs = np.tile([0,0,-1.0], (len(xs),1))
    loc, ir, it = mm.ray.intersects_location(origins, dirs, multiple_hits=False)
    out = np.full(len(xs), np.nan)
    for l, i in zip(loc, ir): out[i] = l[2]
    return out
xs = np.array([126.5,128,130,132,134,136,138,140,142,144,146,148,150,152,154,156,158,160,162,164,166,168,170,172,173.5])
for y in [189, 194, 200, 206, 213, 222, 240, 260, 280, 285.5, 290, 291.9]:
    a = top_profile(cur, y, xs); b = top_profile(pre, y, xs)
    print('Y', y, 'cur', np.round(a,1).tolist())
    print('      pre', np.round(b,1).tolist())
