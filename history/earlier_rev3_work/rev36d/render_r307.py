import sys; sys.path.insert(0, 'project files'); sys.path.insert(0, 'project files')
import numpy as np, trimesh, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, PathPatch
from matplotlib.path import Path as MPath
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
from render_common import draw
S = sc.build('plate')
def tm(n):
    t = to_tm(S[n].man); t.merge_vertices(); return t
U = trimesh.load('project files', process=False)
# STL is in print orientation? check bounds
print('stl bounds', np.round(U.bounds, 2).tolist(), 'scene bounds', np.round(tm('utable').bounds, 2).tolist())
U = tm('utable')  # scene pose is mirrored in X about X 150 relative to build_07
yt = B.YT_NOM
fig = plt.figure(figsize=(20, 13.5), dpi=110, facecolor='white')
fig.suptitle('Rev 3.6d  r3_07 U-table: slide-in 2020 M3 T-nut slots, 6.3 mm mouth, 11.2 mm channel, 4.2 mm deep, with 11.2 x 11.2 mm drop-in pockets', fontsize=15, fontweight='bold', y=0.975)

# A top view
ax = fig.add_axes([0.02, 0.50, 0.50, 0.44])
draw(ax, [(U, (0.30, 0.62, 0.86), 1)], 90, -90)
ax.set_title('A. Top view (looking down, -Z)', fontsize=14)
# pockets
pk = []
for xc in B.SIDE_SLOT_X:
    for y0 in (yt + 22, yt + 50):
        pk.append((xc, y0 + B.TN_POCK / 2))
for (x0, x1), pe in zip(B.FRONT_SLOTS, B.FRONT_POCKET_ENDS):
    px = x0 + B.TN_POCK / 2 if pe == 'lo' else x1 - B.TN_POCK / 2
    pk.append((300.0 - px, yt + B.FRONT_SLOT_YC))   # scene X mirror
for i, (x, y) in enumerate(pk):
    ax.add_patch(Rectangle((x - 5.6, y - 5.6), 11.2, 11.2, fill=False, ec='#c92a2a', lw=2.0))
ax.annotate('11.2 x 11.2 drop-in pocket\nat the front end of each side slot', pk[0], xytext=(118, yt + 48), fontsize=11, color='#c92a2a', ha='center', arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.5), bbox=dict(fc='white', ec='#c92a2a', alpha=0.95))
ax.annotate('', pk[2], xytext=(112, yt + 47), arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.5))
ax.annotate('pocket at the inner end\nof the right-hand slot', pk[4], xytext=(80, yt - 16), fontsize=11, color='#c92a2a', ha='center', arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.5), bbox=dict(fc='white', ec='#c92a2a', alpha=0.95))
ax.annotate('pockets at the far ends\nof the other three slots', pk[6], xytext=(150, yt - 16), fontsize=11, color='#c92a2a', ha='center', arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.5), bbox=dict(fc='white', ec='#c92a2a', alpha=0.95))
ax.annotate('', pk[7], xytext=(156, yt - 13), arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.5))
ax.text(150, yt + 80, 'front bar 17.2 thick (was 16), slot centre Y = yt + 8.6\nside bars 20.1 wide (were 16), thickened inward\nwalls beside the 11.2 channel: front 3.0 / 3.0, sides 5.9 outer / 3.0 inner', fontsize=11, ha='center', bbox=dict(fc='#fff9db', ec='#e67700'))
ax.text(0.99, 0.02, 'red boxes: T-nut loading pockets (slide-in T-nuts drop in here, then slide along the channel)', transform=ax.transAxes, ha='right', fontsize=10.5)

# B iso
ax = fig.add_axes([0.53, 0.50, 0.46, 0.44])
meshes = [(U, (0.30, 0.62, 0.86), 1)]
for n, c in (('clamp0', (0.95, 0.55, 0.15)), ('clamp1', (0.95, 0.55, 0.15)), ('cnut0', (0.75, 0.62, 0.2)), ('cnut1', (0.75, 0.62, 0.2))):
    meshes.append((tm(n), c, 1))
right, up, fwd = draw(ax, meshes, 38, -60)
ax.set_title('B. Isometric from front-left, with r3_07b clamps and 2020 slide-in T-nuts', fontsize=13.5)

# C section across front slot
ax = fig.add_axes([0.03, 0.05, 0.45, 0.39])
def sect_polys(t, origin, normal):
    s = t.section(plane_origin=origin, plane_normal=normal)
    p2, T = s.to_2D() if hasattr(s, 'to_2D') else s.to_planar()
    out = []
    for poly in p2.polygons_full:
        def W(coords):
            c = np.asarray(coords)
            return (T @ np.c_[c, np.zeros(len(c)), np.ones(len(c))].T).T[:, :3]
        out.append((W(poly.exterior.coords), [W(h.coords) for h in poly.interiors]))
    return out
def fill_section(ax, t, origin, normal, color, axes=(1, 2)):
    for w, holes in sect_polys(t, origin, normal):
        verts = [tuple(p[list(axes)]) for p in w]; codes = [MPath.MOVETO] + [MPath.LINETO] * (len(verts) - 2) + [MPath.CLOSEPOLY]
        for h in holes:
            hv = [tuple(p[list(axes)]) for p in h]
            verts += hv; codes += [MPath.MOVETO] + [MPath.LINETO] * (len(hv) - 2) + [MPath.CLOSEPOLY]
        ax.add_patch(PathPatch(MPath(verts, codes), fc=color, ec='black', lw=1.0))
XS = 120.0  # across front slot 2, away from pocket
fill_section(ax, U, (XS, 0, 0), (1, 0, 0), '#74c0fc')
fill_section(ax, tm('cnut0'), (XS, 0, 0), (1, 0, 0), '#d4a017') if False else None
# draw nominal T-nut envelope: base 10 wide, sitting on floor 34.8, neck 6 wide
yc = yt + B.FRONT_SLOT_YC
ax.add_patch(Rectangle((yc - 5.0, 34.8), 10.0, 2.6, fc='#d4a017', ec='black', lw=1.0, alpha=0.9))
ax.add_patch(Rectangle((yc - 3.0, 37.4), 6.0, 2.3, fc='#d4a017', ec='black', lw=1.0, alpha=0.9))
ax.set_xlim(yt - 3, yt + 20.5); ax.set_ylim(31.5, 44.5); ax.set_aspect('equal')
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)'); ax.grid(alpha=0.25)
ax.set_title('C. Section across the front T-slot at X 120 (gold: 2020 M3 T-nut envelope)', fontsize=12.5)
def dim_h(ax, x0, x1, y, text, color='#1864ab'):
    ax.annotate('', (x0, y), (x1, y), arrowprops=dict(arrowstyle='<->', color=color, lw=1.6))
    ax.text((x0 + x1) / 2, y + 0.25, text, color=color, ha='center', fontsize=10.5, fontweight='bold')
def dim_v(ax, x, y0, y1, text, color='#1864ab'):
    ax.annotate('', (x, y0), (x, y1), arrowprops=dict(arrowstyle='<->', color=color, lw=1.6))
    ax.text(x + 0.25, (y0 + y1) / 2, text, color=color, va='center', fontsize=10.5, fontweight='bold')
dim_h(ax, yc - 3.15, yc + 3.15, 41.6, 'mouth 6.3')
dim_h(ax, yc - 5.6, yc + 5.6, 36.6, 'channel 11.2', '#0b7285')
dim_v(ax, yt + 18.6, 34.8, 39.0, '4.2')
dim_v(ax, yt + 18.6, 39.0, 41.0, 'lip 2.0')
dim_v(ax, yt + 18.6, 33.0, 34.8, 'floor 1.8')
ax.annotate('outer wall 3.0', (yt + 1.5, 37), xytext=(yt - 2.6, 43.3), fontsize=10.5, arrowprops=dict(arrowstyle='->', lw=1.1))
ax.annotate('inner wall 3.0', (yt + 15.6, 37), xytext=(yt + 12.5, 43.3), fontsize=10.5, arrowprops=dict(arrowstyle='->', lw=1.1))

# D section across a drop-in pocket on front slot 2 (low-X end)
ax = fig.add_axes([0.53, 0.05, 0.45, 0.39])
x0, x1 = B.FRONT_SLOTS[1]
XP = 300.0 - (x0 + B.TN_POCK / 2)
fill_section(ax, U, (XP, 0, 0), (1, 0, 0), '#74c0fc')
ax.add_patch(Rectangle((yc - 5.0, 41.3), 10.0, 2.6, fc='#d4a017', ec='black', lw=1.0, alpha=0.55))
ax.add_patch(Rectangle((yc - 3.0, 43.9), 6.0, 1.0, fc='#d4a017', ec='black', lw=1.0, alpha=0.55))
ax.annotate('', (yc, 36.5), (yc, 42.0), arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=2.2))
ax.set_xlim(yt - 3, yt + 20.5); ax.set_ylim(31.5, 47.5); ax.set_aspect('equal')
ax.set_xlabel('Y (mm)'); ax.set_ylabel('Z (mm)'); ax.grid(alpha=0.25)
ax.set_title('D. Section across the drop-in pocket of front slot 2 (X %.1f)' % XP, fontsize=12.5)
dim_h(ax, yc - 5.6, yc + 5.6, 45.8, 'pocket open 11.2 wide, lips removed', '#c92a2a')
ax.text(yt + 0.2, 32.0, 'T-nut (ghost) drops straight down through the pocket onto the channel floor,\nthen slides under the lips along the slot. No twisting needed.', fontsize=10.5)
fig.savefig('project files', facecolor='white')
print('saved', pk)
