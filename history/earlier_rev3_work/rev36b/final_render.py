import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from iso import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
import importlib.util
spec2 = importlib.util.spec_from_file_location("old_build", "project files")
OB = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(OB)
exec(open('project files').read().split('d = build_08d()')[0])
S = sc.build("plate")
d = B.build_08d(); c = B.build_08c(); d0 = OB.build_08d(); c0 = OB.build_08c()
hw=[(to_tm(S[n].man), col) for n,col in (("nozzle_power","#e6b800"),("ring_terminal","#333333"),("washer_m6","#bbbbbb"),("nut_m6","#888888"),("pul_F3","#dddddd")) if n in S]
crop=([0,1,0],[0,214,0])
fig=plt.figure(figsize=(26,19))
# row 1: mounted together
views=[(24,-122,'iso front-left'),(20,-58,'iso front-right'),(-28,-100,'from below'),(48,-90,'from above, front')]
for k,(el,az,lab) in enumerate(views):
    ax=fig.add_subplot(3,4,k+1,projection='3d')
    iso(ax, [(d,'#e0b85a'),(c,'#2a9d8f')]+hw, (150,186,185), 40, el, az, 'Rev 3.6b mounted: '+lab, crop=crop)
# row 2: solo noses
ax=fig.add_subplot(3,4,5,projection='3d'); iso(ax, [(d,'#e0b85a')], (150,188,196), 30, 22, -120, 'r3_08d solo nose iso', crop=crop)
ax=fig.add_subplot(3,4,6); draw(ax, d, 'top', 'r3_08d top (rounded nose)', xlim=(134,166), ylim=(177,206), grid=1)
ax=fig.add_subplot(3,4,7); draw(ax, d, 'side', 'r3_08d side (dome blends into taper)', xlim=(177,206), ylim=(186,212), grid=1)
ax=fig.add_subplot(3,4,8); draw(ax, d, 'front', 'r3_08d front', xlim=(134,166), ylim=(186,210), grid=1)
# row 3: nozzle holder
ax=fig.add_subplot(3,4,9,projection='3d'); iso(ax, [(c,'#2a9d8f')]+hw, (150,176,100), 28, -22, -112, 'r3_08c lower boss from below', crop=([0,0,1],[0,0,120]))
ax=fig.add_subplot(3,4,10,projection='3d'); iso(ax, [(c,'#2a9d8f')]+hw, (150,176,100), 28, 32, -70, 'r3_08c lower boss from above', crop=([0,0,1],[0,0,120]))
ax=fig.add_subplot(3,4,11); draw(ax, c, 'top', 'r3_08c top (boss nose rounded, stem/plate untouched)', xlim=(138,162), ylim=(162,192), grid=1)
ax=fig.add_subplot(3,4,12,projection='3d'); iso(ax, [(d0,'#e0b85a'),(c0,'#2a9d8f')], (150,186,185), 40, 24, -122, 'Before (Rev 3.6) for comparison', crop=crop)
fig.suptitle('Rev 3.6b: rounded noses on r3_08d upper arm and r3_08c lower nozzle boss (material removed only)', fontsize=15)
plt.tight_layout(); plt.savefig('_rev36b/rev36b_rounded_noses.png', dpi=80)
