from common import *
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
cur = eng('r3_08d_upper_arm_x1.stl'); cur.apply_translation([0,0,188])
pre = eng('_archive/r3_08d_upper_arm_x1_rev36b_pre_rev36c.stl'); pre.apply_translation([0,0,188])
fig, axs = plt.subplots(2, 2, figsize=(16, 12), facecolor='white')
ys = np.arange(179.6, 292, 0.5)
def crown(mm, x):
    o = np.c_[np.full(len(ys), x), ys, np.full(len(ys), 260.0)]
    d = np.tile([0,0,-1.0], (len(ys),1))
    loc, ir, it = mm.ray.intersects_location(o, d, multiple_hits=False)
    out = np.full(len(ys), np.nan)
    for l, i in zip(loc, ir): out[i] = max(out[i], l[2]) if not np.isnan(out[i]) else l[2]
    return out
ax = axs[0,0]
for x, c in [(150,'k'), (142,'b'), (160,'b'), (134,'g'), (166,'r')]:
    ax.plot(ys, crown(cur, x), c, label=f'36c x={x}')
ax.plot(ys, crown(pre, 150), 'k--', label='pre-round centre')
ax.legend(); ax.set_title('side silhouette: top z vs y'); ax.grid(True); ax.set_aspect('equal')
# cross sections
for ax, y in zip([axs[0,1], axs[1,0], axs[1,1]], [189.0, 200.0, 240.0]):
    xs = np.arange(125.5, 174.6, 0.25)
    for mm, c, lab in [(cur,'b','36c'), (pre,'k','pre')]:
        o = np.c_[xs, np.full(len(xs), y), np.full(len(xs), 260.0)]
        d = np.tile([0,0,-1.0], (len(xs),1))
        loc, ir, it = mm.ray.intersects_location(o, d, multiple_hits=False)
        out = np.full(len(xs), np.nan)
        for l, i in zip(loc, ir): out[i] = l[2]
        ax.plot(xs, out, c, label=lab)
    ax.set_title(f'cross section Y={y}'); ax.legend(); ax.grid(True); ax.set_aspect('equal')
plt.tight_layout(); plt.savefig('_rev36e/inspect.png', dpi=80)
