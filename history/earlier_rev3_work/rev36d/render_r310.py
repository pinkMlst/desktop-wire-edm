import sys; sys.path.insert(0, 'project files'); sys.path.insert(0, 'project files')
import numpy as np, trimesh, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
from render_common import draw, proj
S = sc.build('plate')
def tm(n):
    t = to_tm(S[n].man); t.merge_vertices(); return t
bolts = []; nuts = []
for zz in B.TK_MOUNT_Z_36D:
    xx = B.TK_MOUNT_X_36D
    bolts.append(to_tm(cyl_y(3.0, B.TK_FL_Y0, B.TK_FL_Y0 + 12.0, xx, zz) + cyl_y(5.5, B.TK_FL_Y0 - 3.0, B.TK_FL_Y0, xx, zz, 6)))
    nuts.append(to_tm(B.hexprism_y(5.43, B.TK_SLOT_Y0_36D + 0.2, B.TK_SLOT_Y0_36D + 2.6, xx, zz) - cyl_y(2.5, 290, 300, xx, zz)))
bolt = trimesh.util.concatenate(bolts); nut = trimesh.util.concatenate(nuts)
m4 = []
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        m4.append(to_tm(cyl_x(4.0, 139.6 - 8.0, 139.6, B.TK_Y + dy, B.TK_Z + dz) + cyl_x(7.6, 139.6, 139.6 + 2.2, B.TK_Y + dy, B.TK_Z + dz)))
m4 = trimesh.util.concatenate(m4)
C = dict(p08=(0.91, 0.35, 0.05), p09=(0.20, 0.55, 0.85), p10=(0.15, 0.65, 0.35), p08d=(0.97, 0.55, 0.25),
         motor=(0.45, 0.47, 0.50), spool=(0.85, 0.75, 0.35), bolt=(0.15, 0.15, 0.18), nut=(0.75, 0.62, 0.20), m4=(0.55, 0.10, 0.55), tie=(0.3, 0.3, 0.3))
fig = plt.figure(figsize=(20, 13.5), dpi=110, facecolor='white')
fig.suptitle('Rev 3.6d  r3_10 worm take-up bracket mounted on r3_08: 2 x M3x12 at X 167, Z 144 and Z 182 (38 mm vertical spread) into 5.80 mm captive-nut slots', fontsize=17, fontweight='bold', y=0.975)

# A: view from +X (M4 insertion side), zoomed on the bracket
ax = fig.add_axes([0.01, 0.50, 0.40, 0.44])
right, up, fwd = draw(ax, [(tm('p08'), C['p08'], 1), (tm('p09'), C['p09'], 1), (tm('motor_take'), C['motor'], 1), (tm('spool_take'), C['spool'], 1), (tm('p10'), C['p10'], 1), (bolt, C['bolt'], 1), (m4, C['m4'], 1)], 0, 0)
ax.set_title('A. Looking from +X (M4 bolt insertion side), zoomed on r3_10', fontsize=14, pad=6)
lab = {(-14, -11): ('bottom-front M4', (236, 124)), (14, -11): ('bottom-rear M4', (296, 124)),
       (-14, 29): ('top-front M4', (236, 196)), (14, 29): ('top-rear M4', (284, 198))}
for (dy, dz), (name, tgt) in lab.items():
    x, y = proj((150, B.TK_Y + dy, B.TK_Z + dz), right, up)
    ax.add_patch(Circle((x, y), 4.6, fill=False, ec='#c92a2a', lw=2.0, ls='--'))
    ax.annotate(name + '\nclear from +X', (x, y), xytext=tgt, fontsize=10.5, color='#c92a2a', ha='center', va='center',
                arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.4), bbox=dict(fc='white', ec='#c92a2a', alpha=0.95, pad=2))
for zz, ty in zip(B.TK_MOUNT_Z_36D, (132, 192)):
    x, y = proj((B.TK_MOUNT_X_36D, 287, zz), right, up)
    ax.annotate('M3x12 head', (x, y), xytext=(304, ty - 1 if zz > 160 else ty + 1), fontsize=10.5, color='black', ha='center', va='center', arrowprops=dict(arrowstyle='->', lw=1.2), bbox=dict(fc='white', ec='black', alpha=0.95, pad=2))
xa, ya = proj((B.TK_MOUNT_X_36D, 287, 144), right, up); xb, yb = proj((B.TK_MOUNT_X_36D, 287, 182), right, up)
ax.annotate('', (xa + 4.5, ya), (xb + 4.5, yb), arrowprops=dict(arrowstyle='<->', color='#1864ab', lw=2.2))
ax.text(xa + 6, (ya + yb) / 2, '38 mm', color='#1864ab', fontsize=11.5, fontweight='bold', va='center')
ax.set_xlim(230, 314); ax.set_ylim(118, 202)
ax.text(0.5, -0.045, 'green r3_10 | orange r3_08 | blue r3_09 | grey worm gearbox | yellow take-up spool | purple M4 bolts', transform=ax.transAxes, fontsize=9.5, bbox=dict(fc='white', ec='none', alpha=0.85))

# B: iso from +X +Y
ax = fig.add_axes([0.40, 0.50, 0.33, 0.44])
right, up, fwd = draw(ax, [(tm('p08'), C['p08'], 1), (tm('p09'), C['p09'], 1), (tm('motor_take'), C['motor'], 1), (tm('p10'), C['p10'], 1), (bolt, C['bolt'], 1), (m4, C['m4'], 1)], 22, 35)
ax.set_title('B. Isometric from +X, +Y (rear-right)', fontsize=14, pad=6)
for dy, dz in ((-14, -11), (14, -11), (-14, 29), (14, 29)):
    p0 = (172, B.TK_Y + dy, B.TK_Z + dz); p1 = (146, B.TK_Y + dy, B.TK_Z + dz)
    a = proj(p0, right, up); b = proj(p1, right, up)
    ax.annotate('', b, a, arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.8))
ax.text(0.02, 0.95, 'red arrows: straight hex-key / bolt\ninsertion from +X into all 4 M4 holes', transform=ax.transAxes, fontsize=11, color='#c92a2a', va='top', bbox=dict(fc='white', ec='#c92a2a', alpha=0.9))

# C: rear view from +Y, hanger transparent-ish, showing captive nuts
ax = fig.add_axes([0.73, 0.50, 0.26, 0.44])
hang = tm('p08')
right, up, fwd = draw(ax, [(hang, C['p08'], 0.35), (tm('p10'), C['p10'], 1), (bolt, C['bolt'], 1), (nut, C['nut'], 1)], 0, 90)
ax.set_title('C. From behind (+Y): r3_08 made translucent', fontsize=13, pad=6)
for zz in B.TK_MOUNT_Z_36D:
    x, y = proj((B.TK_MOUNT_X_36D, 296, zz), right, up)
    ax.annotate('M3 captive nut\nin 5.80 mm slot', (x, y), xytext=(x + (-14 if zz > 160 else 14), y + (12 if zz > 160 else -12)), fontsize=10.5, ha='center', arrowprops=dict(arrowstyle='->', lw=1.2), bbox=dict(fc='white', ec='black', alpha=0.9, pad=2))
ax.text(0.02, 0.02, 'slots open on the +X edge (X 174)\nfor sliding the nuts in from the side', transform=ax.transAxes, fontsize=10)

# D: section through top bolt plane Z=182, looking down
ax = fig.add_axes([0.02, 0.04, 0.46, 0.40])
def sect_polys(t, origin, normal):
    s = t.section(plane_origin=origin, plane_normal=normal)
    if s is None: return []
    p2, T = s.to_2D() if hasattr(s, 'to_2D') else s.to_planar()
    out = []
    for poly in p2.polygons_full:
        pts = np.c_[np.asarray(poly.exterior.coords), np.zeros(len(poly.exterior.coords)), np.ones(len(poly.exterior.coords))]
        w = (T @ pts.T).T[:, :3]
        holes = [(T @ np.c_[np.asarray(h.coords), np.zeros(len(h.coords)), np.ones(len(h.coords))].T).T[:, :3] for h in poly.interiors]
        out.append((w, holes))
    return out
from matplotlib.patches import PathPatch
from matplotlib.path import Path as MPath
def fill_section(ax, t, origin, normal, color, axes=(0, 1), lw=1.0):
    for w, holes in sect_polys(t, origin, normal):
        verts = [tuple(p[list(axes)]) for p in w]; codes = [MPath.MOVETO] + [MPath.LINETO] * (len(verts) - 2) + [MPath.CLOSEPOLY]
        for h in holes:
            hv = [tuple(p[list(axes)]) for p in h]
            verts += hv; codes += [MPath.MOVETO] + [MPath.LINETO] * (len(hv) - 2) + [MPath.CLOSEPOLY]
        ax.add_patch(PathPatch(MPath(verts, codes), fc=color, ec='black', lw=lw))
Z = 182.0
fill_section(ax, tm('p08'), (0, 0, Z), (0, 0, 1), '#f08c46')
fill_section(ax, tm('p10'), (0, 0, Z), (0, 0, 1), '#51cf66')
fill_section(ax, bolt, (0, 0, Z), (0, 0, 1), '#343a40')
fill_section(ax, nut, (0, 0, Z), (0, 0, 1), '#d4a017')
fill_section(ax, tm('motor_take'), (0, 0, Z), (0, 0, 1), '#adb5bd')
ax.set_xlim(128, 180); ax.set_ylim(276, 304); ax.set_aspect('equal'); ax.invert_yaxis()
ax.set_xlabel('X (mm)'); ax.set_ylabel('Y (mm)'); ax.grid(alpha=0.25)
ax.set_title('D. Horizontal section at Z 182 (top M3x12), seen from above', fontsize=13)
ax.annotate('M3x12: head on flange front Y 287,\nshank 12 mm, tip at Y 299', (167, 290), xytext=(140, 280), fontsize=10.5, arrowprops=dict(arrowstyle='->', lw=1.2), bbox=dict(fc='white', ec='black', alpha=0.9))
ax.annotate('captive nut in slot\nY 294.6 to 297.4', (167, 296), xytext=(172, 302.5), fontsize=10.5, arrowprops=dict(arrowstyle='->', lw=1.2), bbox=dict(fc='white', ec='black', alpha=0.9))
ax.annotate('r3_10 right flange\nY 287 to 292 (5.0 thick)', (166, 289.5), xytext=(150, 300), fontsize=10.5, arrowprops=dict(arrowstyle='->', lw=1.2), bbox=dict(fc='white', ec='black', alpha=0.9))
ax.annotate('top-rear M4 axis Y 281.2:\nflange starts at Y 287, 5.8 mm clear', (150, 281.2), xytext=(130, 284.5), fontsize=10.5, color='#c92a2a', arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.2), bbox=dict(fc='white', ec='#c92a2a', alpha=0.9))

# E: vertical section at X=167 looking from +X, showing stack
ax = fig.add_axes([0.54, 0.04, 0.44, 0.40])
X = 167.0
fill_section(ax, tm('p08'), (X, 0, 0), (1, 0, 0), '#f08c46', axes=(1, 2))
fill_section(ax, tm('p10'), (X, 0, 0), (1, 0, 0), '#51cf66', axes=(1, 2))
fill_section(ax, bolt, (X, 0, 0), (1, 0, 0), '#343a40', axes=(1, 2))
fill_section(ax, nut, (X, 0, 0), (1, 0, 0), '#d4a017', axes=(1, 2))
ax.set_xlim(282, 303); ax.set_ylim(132, 192); ax.set_aspect('equal')
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)'); ax.grid(alpha=0.25)
ax.set_title('E. Vertical section at X 167 through both M3x12 bolts', fontsize=13)
ax.annotate('', (300.5, 144), (300.5, 182), arrowprops=dict(arrowstyle='<->', color='#1864ab', lw=2.2))
ax.text(301, 163, '38 mm', color='#1864ab', fontsize=12, fontweight='bold', rotation=90, va='center')
ax.text(283, 187.5, 'Stack: flange 5.0 + hanger front wall 2.6 + nut slot 2.8 = 10.4 mm, within M3x12', fontsize=10)
fig.savefig('project files', facecolor='white')
print('saved')
