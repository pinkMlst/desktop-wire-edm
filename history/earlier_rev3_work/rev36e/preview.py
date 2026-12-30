import sys
sys.path.insert(0, 'project files')
sys.path.insert(0, 'project files')
sys.path.insert(0, 'project files')
import numpy as np, trimesh
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import scene_rev3 as S
from r3_lib import *
import build_rev3 as B
from render_common import draw
from common import eng

sc = S.build('plate')
arm = B.to_tm(B.build_08d())
hold = B.to_tm(sc['p08c'].man)
old = eng('_archive/r3_08d_upper_arm_x1_rev36d_pre_rev36e.stl'); old.apply_translation([0,0,188])
GOLD = (0.78, 0.62, 0.28)
BLUE = (0.45, 0.58, 0.70)

fig = plt.figure(figsize=(20, 13), facecolor='white')
gs = GridSpec(2, 4, figure=fig, height_ratios=[1, 1.05])
views = [
    (gs[0,0], [(arm, GOLD, 1), (hold, BLUE, 1)], 22, -55, 'mounted with r3_08c, iso front-left'),
    (gs[0,1], [(arm, GOLD, 1)], 22, -55, 'solo iso front-left'),
    (gs[0,2], [(arm, GOLD, 1)], 22, -125, 'solo iso front-right'),
    (gs[0,3], [(arm, GOLD, 1)], 89, -90, 'solo top'),
    (gs[1,0], [(arm, GOLD, 1)], 0, 0, 'solo side'),
]
for spec, meshes, e, a, title in views:
    ax = fig.add_subplot(spec)
    draw(ax, meshes, e, a)
    ax.set_title(title, fontsize=12)

# cross sections
def outline(mm, y):
    s = mm.section(plane_origin=[0,y,0], plane_normal=[0,1,0])
    return [] if s is None else s.discrete

ax = fig.add_subplot(gs[1,1:3])
ys = np.arange(179.6, 291.9, 0.35)
def crown(mm):
    o = np.c_[np.full(len(ys), 150.0), ys, np.full(len(ys), 260.0)]
    d = np.tile([0.,0,-1], (len(ys),1))
    loc, ir, it = mm.ray.intersects_location(o, d, multiple_hits=True)
    out = np.full(len(ys), np.nan)
    for l,i in zip(loc, ir):
        if np.isnan(out[i]) or l[2] > out[i]:
            out[i] = l[2]
    return out
ax.plot(ys, crown(old), color='0.55', lw=1.6, label='Rev 3.6c crown')
ax.plot(ys, crown(arm), color='#1f4e9a', lw=2.0, label='Rev 3.6e crown')
ax.axvline(189.0, color='0.8', lw=0.8)
ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)')
ax.set_title('centre profile, nose to rear flange', fontsize=12)
ax.legend(loc='lower right', fontsize=9)

ax = fig.add_subplot(gs[1,3])
def top_curve(mm, y):
    xs = np.linspace(124.5, 175.5, 260)
    o = np.c_[xs, np.full(len(xs), y), np.full(len(xs), 260.0)]
    d = np.tile([0.,0,-1], (len(xs),1))
    loc, ir, it = mm.ray.intersects_location(o, d, multiple_hits=True)
    out = np.full(len(xs), np.nan)
    for l,i in zip(loc, ir):
        if np.isnan(out[i]) or l[2] > out[i]:
            out[i] = l[2]
    return xs, out
for y, c in [(189.0, '#b23a48'), (200.0, '#d08a1e'), (240.0, '#1f4e9a'), (291.5, '#2e7d4f')]:
    xs, z = top_curve(arm, y)
    ax.plot(xs, z, color=c, lw=1.8, label=f'Rev 3.6e Y={y:.0f}')
    xs, z = top_curve(old, y)
    ax.plot(xs, z, color=c, lw=0.9, ls='--', alpha=0.6)
ax.set_aspect('equal'); ax.grid(True, alpha=0.3)
ax.set_ylim(186, 232)
ax.set_title('top profile of cross-sections (dashed = Rev 3.6c)', fontsize=11)
ax.legend(fontsize=8, loc='lower center')
fig.suptitle('Rev 3.6e  r3_08d upper arm: nose ellipse carried back along the spine', fontsize=15)
plt.tight_layout()
fig.savefig('_rev36e/rev36e_r3_08d_profile.png', dpi=110, facecolor='white')
print('saved')
