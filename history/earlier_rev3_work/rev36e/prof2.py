from common import *
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
xs = np.round(np.arange(137.0, 163.01, 1.0),2)
for y in [189,190,191.1,192,194,196,198,200,201.5,203,205,206,208]:
    origins = np.c_[xs, np.full(len(xs), y), np.full(len(xs), 240.0)]
    dirs = np.tile([0,0,-1.0], (len(xs),1))
    loc, ir, it = cur.ray.intersects_location(origins, dirs, multiple_hits=False)
    out = np.full(len(xs), np.nan)
    for l, i in zip(loc, ir): out[i] = l[2]
    print(y, np.round(out,1).tolist())
print('xs', xs.tolist())
# side profile: for given z, min/max x
