import sys
sys.path.insert(0, "project files"); sys.path.insert(0, "project files")
import numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
import scene_rev3 as S
from r3_lib import to_tm
from render_detail import render, Cam
sc = S.build("plate")
def T(n): return to_tm(sc[n].man)
def crop(m, lo, hi):
    b = trimesh.creation.box(extents=np.array(hi) - np.array(lo))
    b.apply_translation((np.array(hi) + np.array(lo)) / 2)
    return trimesh.boolean.intersection([m, b])
tank = crop(T("tank"), [236, 110, -3], [252, 215, 101])
rim = crop(T("tank_rim"), [236, 110, 80], [254, 215, 103])
utable = crop(T("utable"), [215, 98.75, 33], [243.8, 218.75, 41])
rail = crop(T("railY"), [284, 100, 20], [296, 215, 28])
screw = crop(T("screwY"), [286, 100, 41], [294, 215, 49])
base = [(T("p05"), "#d9480f"), (T("p05b"), "#d9a441"), (tank, "#4dabf7"), (rim, "#9775fa"),
        (utable, "#adb5bd"), (T("carY"), "#2f9e44"), (rail, "#495057"), (screw, "#868e96")]
W, H = 1400, 1050
views = [
 ("1. Isometric - Front-Left (inboard drop leg, 10 mm upper leg + haunches)", (1.0, -1.0, 0.65)),
 ("2. Isometric - Front-Right (open MGN12H saddle, r3_05b)", (-1.0, -1.0, 0.65)),
 ("3. Front View - Looking +Y (right tank wall, rim, U-table, rail, leadscrew)", (0.0, -1.0, 0.0)),
 ("4. Side View - Looking -X (outboard: rail, carriage, leadscrew, r3_05b)", (1.0, 0.0, 0.0)),
]
fig, axs = plt.subplots(2, 2, figsize=(20, 15.4), dpi=110)
fig.suptitle("Driven Y-Carriage r3_05, Rev 3.8 Option 2: 10 mm upper drop leg + 3 mm top arch haunches, 46 mm wide\n"
             "Orange = r3_05 | Gold = r3_05b | Blue = right tank wall | Purple = tank rim | Grey = r3_07 U-table | Green = MGN12H | Grey rod = Tr8x2 leadscrew\n"
             "Upper drop leg 7 -> 10 mm from Z 59 to 118 (45 deg taper Z 56 to 59, 15 mm above U-table) | 3 mm 45 deg haunches at both top inside corners, Z 103 to 106",
             fontsize=15, fontweight="bold")
for ax, (title, d) in zip(axs.ravel(), views):
    img, _ = render(base, Cam(d), W, H, margin=0.05)
    ax.imshow(img); ax.set_title(title, fontsize=14, fontweight="bold"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#adb5bd")
plt.tight_layout(rect=(0, 0, 1, 0.93))
plt.savefig("project files")
print("saved")
