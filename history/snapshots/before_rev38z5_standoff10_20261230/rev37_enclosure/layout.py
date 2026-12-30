import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle
import enclosure37_unified as E
from r3_lib import *

fig = plt.figure(figsize=(18, 11), dpi=110)
fig.patch.set_facecolor('white')

# ---------- Panel 1: rear view (looking from +Y toward -Y), X horizontal, Z vertical ----------
ax = fig.add_axes([0.04, 0.08, 0.58, 0.84])
ax.set_aspect('equal'); ax.set_title('X-Z view, X to the right: unified enclosure on the designer columns', fontsize=12)
# frame
ax.add_patch(Rectangle((0, 0), 300, 20, fc='#cfd6dd', ec='#6b7785', label='rear base 2020'))
ax.add_patch(Rectangle((0, 128), 300, 20, fc='#cfd6dd', ec='#6b7785'))
ax.add_patch(Rectangle((E.COL_L[0], 20), 20, 108, fc='#dfe5ea', ec='#6b7785'))
ax.add_patch(Rectangle((E.COL_R[0], 20), 20, 108, fc='#dfe5ea', ec='#6b7785'))
# rear lower T plates (moved with columns): centred on column, 60 wide, Z 0..60
for c in E.COLC:
    ax.add_patch(Rectangle((c-30, 0), 60, 60, fc='none', ec='#1f77b4', ls='--', lw=1))
# motors
ax.add_patch(Rectangle((-46, 151.8), 34, 42.4, fc='#343a40', ec='k'))
ax.text(-29, 173, 'X NEMA17', color='w', ha='center', va='center', fontsize=8, rotation=90)
ax.add_patch(Rectangle((268.9, 23.9), 42.2, 42.3, fc='#343a40', ec='k'))
ax.text(290, 45, 'Y NEMA17', color='w', ha='center', va='center', fontsize=8, rotation=90)
# enclosure outline
ax.add_patch(Rectangle((E.X0, E.Z0), E.X1-E.X0, E.Z1-E.Z0, fc='#ffe8d6', ec='#e8590c', lw=2))
# walls / partitions
ax.add_patch(Rectangle((E.IX0, E.IZ0), E.IX1-E.IX0, E.IZ1-E.IZ0, fc='#fff6ee', ec='#e8590c', lw=0.8))
for (a, b) in (E.P_A, E.P_B):
    ax.add_patch(Rectangle((a, E.IZ0), b-a, E.IZ1-E.IZ0, fc='#f4c7a8', ec='#e8590c'))
# boards
ax.add_patch(Rectangle((E.LB[0], E.LB_Z[0]), 50, 70, fc='#2b6cb0', ec='k', alpha=0.85))
ax.text(np.mean(E.LB), 104, 'LOGIC\n70 x 50\n(X motor side)', color='w', ha='center', va='center', fontsize=9)
ax.add_patch(Rectangle((E.PB[0], E.LB_Z[0]), 50, 70, fc='#c86b28', ec='k', alpha=0.9))
ax.text(np.mean(E.PB), 100, 'POWER\n70 x 50\n(middle)', color='w', ha='center', va='center', fontsize=9)
ax.add_patch(Rectangle((E.UB[0], E.UB_Z[0]), E.UNO_W, 68.58, fc='#0b7285', ec='k', alpha=0.9))
ax.text(np.mean(E.UB), 98, 'UNO +\nCNC SHIELD\n68.6 x 53.3\n(Y motor side)', color='w', ha='center', va='center', fontsize=9)
# USB
ax.add_patch(Rectangle((E.USB_CX-6, E.UB_Z[1]), 12, 6.3, fc='#adb5bd', ec='k'))
ax.add_patch(Rectangle((E.USB_CX-E.USB_W/2, 138.0), E.USB_W, E.Z1-138.0+0.5, fc='none', ec='#c92a2a', lw=1.5, ls=':'))
ax.annotate('USB-B UP', xy=(E.USB_CX, E.Z1+1), xytext=(E.USB_CX+22, E.Z1+8), ha='center', fontsize=9, color='#c92a2a',
            arrowprops=dict(arrowstyle='->', color='#c92a2a', lw=1.6))
# ports
for k, p in E.PORTS.items():
    if k == 'usb': continue
    if p['wall'] == 'top':
        ax.add_patch(Rectangle((p['c']-p['w']/2, E.Z1-p['depth']), p['w'], p['depth'], fc='white', ec='#2f9e44', lw=1.4))
        ax.text(p['c']-2.0, E.Z1+3.0, p['label'], ha='left', va='bottom', fontsize=7, color='#2b8a3e', rotation=90)
    elif p['wall'] == 'bot':
        ax.add_patch(Rectangle((p['c']-p['w']/2, E.Z0), p['w'], p['depth'], fc='white', ec='#2f9e44', lw=1.4))
        ax.text(p['c'], E.Z0-2.5, p['label'], ha='center', va='top', fontsize=7, color='#2b8a3e', rotation=90)
    elif p['wall'] == 'right':
        ax.add_patch(Rectangle((E.X1-p['depth'], p['c']-p['w']/2), p['depth'], p['w'], fc='white', ec='#2f9e44', lw=1.4))
        ax.text(E.X1+2, p['c'], p['label'], ha='left', va='center', fontsize=7, color='#2b8a3e')
    elif p['wall'] == 'left':
        ax.add_patch(Rectangle((E.X0, p['c']-p['w']/2), p['depth'], p['w'], fc='white', ec='#2f9e44', lw=1.4))
        ax.text(E.X0-2, p['c'], p['label'], ha='right', va='center', fontsize=7, color='#2b8a3e')
# mount slots
for cx in E.COLC:
    for z in E.MOUNT_Z:
        ax.add_patch(Rectangle((cx-E.MOUNT_SLOT_L/2, z-1.7), E.MOUNT_SLOT_L, 3.4, fc='#495057', ec='k'))
# lid screws
for (x, z) in E.LID_SCREWS:
    ax.add_patch(Circle((x, z), 3.0, fc='none', ec='#862e9c', lw=1.2))
# dimensions
def dim_h(x0, x1, z, text, color='#212529'):
    ax.annotate('', xy=(x0, z), xytext=(x1, z), arrowprops=dict(arrowstyle='<->', color=color, lw=1))
    ax.text((x0+x1)/2, z+1.2, text, ha='center', va='bottom', fontsize=8, color=color)
def dim_v(z0, z1, x, text, color='#212529'):
    ax.annotate('', xy=(x, z0), xytext=(x, z1), arrowprops=dict(arrowstyle='<->', color=color, lw=1))
    ax.text(x+1.2, (z0+z1)/2, text, ha='left', va='center', fontsize=8, color=color, rotation=90)
dim_h(E.X0, E.X1, 188.0, 'enclosure 180.0 wide (X 60..240)')
dim_h(E.COL_L[1], E.COL_R[0], 112, 'gap 110.0', '#1c7ed6')
dim_h(0, E.COL_L[0], 30, '75.0', '#1c7ed6')
dim_h(E.COL_R[1], 300, 30, '75.0', '#1c7ed6')
dim_v(E.Z0, E.Z1, 246, '86.0 tall (Z 62..148)')
ax.plot([0, 300], [149.5, 149.5], color='#e03131', ls='--', lw=0.8)
ax.text(252, 151.0, 'carriage skirt underside Z 149.5', ha='left', fontsize=7, color='#e03131')
ax.set_xlim(-55, 320); ax.set_ylim(-48, 215)
ax.set_xlabel('X (mm)'); ax.set_ylabel('Z (mm)')
ax.grid(alpha=0.2)

# ---------- Panel 2: side section (Y horizontal, Z vertical) ----------
ax2 = fig.add_axes([0.66, 0.52, 0.32, 0.40])
ax2.set_aspect('equal'); ax2.set_title('Side section: depth and clearances', fontsize=11)
ax2.add_patch(Rectangle((320, 20), 20, 108, fc='#dfe5ea', ec='#6b7785'))
ax2.text(330, 74, 'column', ha='center', fontsize=8, rotation=90)
ax2.add_patch(Rectangle((320, 128), 20, 20, fc='#cfd6dd', ec='#6b7785'))
ax2.add_patch(Rectangle((320, 0), 20, 20, fc='#cfd6dd', ec='#6b7785'))
ax2.add_patch(Rectangle((340, 0), 5, 60, fc='none', ec='#1f77b4', ls='--'))
ax2.add_patch(Rectangle((E.Y0, E.Z0), E.RIM-E.Y0, E.Z1-E.Z0, fc='#ffe8d6', ec='#e8590c', lw=1.6))
ax2.add_patch(Rectangle((E.RIM, E.Z0), E.LID_T, E.Z1-E.Z0, fc='#ffd8b8', ec='#e8590c', lw=1.2))
# boards
ax2.add_patch(Rectangle((E.BD_Y0, E.LB_Z[0]), 1.6, 70, fc='#c86b28', ec='k'))
ax2.add_patch(Rectangle((E.BD_Y0+1.6, 80), 27.0, 40, fc='#fab005', ec='k', alpha=0.6))
ax2.text(E.BD_Y0+15, 100, 'components\n(max 29.2)', ha='center', va='center', fontsize=7)
ax2.add_patch(Rectangle((352, -5), 113, 50, fc='#adb5bd', ec='k', alpha=0.5))
ax2.text(400, 20, 'DROK 60 V PSU (top Z 45)', ha='center', fontsize=8)
# carriage skirt behind
ax2.add_patch(Rectangle((340.2, 149.5), 8.8, 17.5, fc='#e8590c', alpha=0.35, ec='#e8590c'))
ax2.text(352, 158, 'carriage skirt\nZ 149.5+', fontsize=7)
ax2.annotate('', xy=(E.Y0, 54), xytext=(E.Y_LID, 54), arrowprops=dict(arrowstyle='<->', lw=1))
ax2.text((E.Y0+E.Y_LID)/2, 55, 'depth %.1f' % (E.Y_LID-E.Y0), ha='center', fontsize=8)
ax2.set_xlim(310, 470); ax2.set_ylim(-10, 175)
ax2.set_xlabel('Y (mm)'); ax2.set_ylabel('Z (mm)'); ax2.grid(alpha=0.2)

# ---------- Panel 3: notes ----------
ax3 = fig.add_axes([0.66, 0.06, 0.32, 0.40]); ax3.axis('off')
bays = [
 'Feasible: all 3 boards stand long-side vertical, side by side.',
 'Outer size: %.1f x %.1f x %.1f mm (X x depth Y x Z)' % (E.X1-E.X0, E.Y_LID-E.Y0, E.Z1-E.Z0),
 'Logic bay %.1f wide, Power bay %.1f, Uno bay %.1f' % (E.P_A[0]-E.IX0, E.P_B[0]-E.P_A[1], E.IX1-E.P_B[1]),
 'Partitions %.1f mm isolate the 60 V Power board from Logic and Uno' % E.PART_T,
 'Columns: L 75..95, R 205..225 (gap 110, 75 from edges).',
 'Mount slots +-3 mm also fit 76 mm edge / 108 gap.',
 '4 x M3 into slide-in T-nuts in the column rear slots',
 '(2 per column, Z 76 and 118), heads inside, lid off.',
 'Top Z 148.0, 1.5 mm under the carriage skirt (Z 149.5).',
 'Bottom Z 62.0, 2.0 mm above the rear T-plates (Z 60).',
 'Lid: 4 x M3 along the top band, vents over Power + Uno.',
 'Print base back-down, lid outer-face-down: support-free.',
 'Material: ABS recommended (MOSFET heat near PLA).',
]
ax3.text(0, 1, '\n'.join(bays), va='top', fontsize=9.5, family='DejaVu Sans')
fig.savefig(E.OUTD + 'unified_enclosure_layout.png', dpi=110)
print('saved')
