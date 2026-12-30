import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from iso import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh
import build_rev3 as B
from r3_lib import *
d=trimesh.load(sys.argv[1])
c=to_tm(B.build_08c())
fig=plt.figure(figsize=(26,16))
for k,(el,az,lab) in enumerate([(28,-120,'iso front-left'),(28,-60,'iso front-right'),(60,-90,'from above front'),(30,130,'iso rear')]):
    ax=fig.add_subplot(2,4,k+1,projection='3d'); iso(ax,[(d,'#e0b85a')],(150,236,208),118,el,az,lab)
for k,(el,az,lab) in enumerate([(25,-110,'mounted front-left'),(25,-70,'mounted front-right'),(5,180,'side'),(70,-90,'top')]):
    ax=fig.add_subplot(2,4,5+k,projection='3d'); iso(ax,[(d,'#e0b85a'),(c,'#2a9d8f')],(150,225,190),140,el,az,lab)
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=80)
