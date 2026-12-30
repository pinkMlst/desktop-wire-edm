import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
import numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import scene_rev3 as S
from r3_lib import to_tm
from render_detail import render, Cam
sc=S.build("plate")
print([k for k in sc if "dowel" in k or "spool" in k])
def T(n): return to_tm(sc[n].man)
core=["p08","p08f","spool_supply","bolt_spool","nut_adjust","felt_spool","washer_spool","cscrew_r0","cnut_r0"]
core+= [k for k in sc if "dowel" in k]
ctx=["beam","railX","carX","p08e","nutX_flange"]
def items(names):
    return [(T(n), sc[n].color) for n in names if n in sc]
W,H=1400,1050
views=[
 ("1. Isometric - Front-Right (r3_08 + r3_08f + spool)", core, (1.0,-1.0,0.65)),
 ("2. Isometric - Rear-Left (r3_08 + r3_08f + spool)", core, (-1.0,1.0,0.65)),
 ("3. Side View - Looking -X (with X-beam & r3_08e context)", core+ctx, (1.0,0.0,0.0)),
 ("4. Front View - Looking +Y (with X-beam & r3_08e context)", core+ctx, (0.0,-1.0,0.0)),
]
fig,axs=plt.subplots(2,2,figsize=(20,15.4),dpi=110)
fig.suptitle("X-Carriage (r3_08) + Spool Cradle (r3_08f) & Supply Spool - 4-view sheet, Rev 3.8\nOrange = r3_08 | Blue = r3_08f | Gold = supply spool | Tan = r3_08e | Grey = X-beam & hardware\nFront tie bolts removed; single rear-center vertical M3x12 into rear-entry captive nut; round wire window dia 32.5", fontsize=15, fontweight="bold")
for ax,(title,names,d) in zip(axs.ravel(),views):
    img,_=render(items(names), Cam(d), W, H, margin=0.05)
    ax.imshow(img); ax.set_title(title, fontsize=14, fontweight="bold"); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color("#adb5bd")
plt.tight_layout(rect=(0,0,1,0.94))
plt.savefig("project files")
print("saved")
