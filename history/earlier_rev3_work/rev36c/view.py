import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from iso import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import build_rev3 as B
from r3_lib import *
exec(open('project files').read().split('d = build_08d()')[0])
d=B.build_08d(); c=B.build_08c()
fig=plt.figure(figsize=(26,14))
for k,(el,az,lab) in enumerate([(30,-125,'iso front-left'),(30,-55,'iso front-right'),(60,-90,'from above front'),(25,125,'iso rear-right')]):
    ax=fig.add_subplot(2,4,k+1,projection='3d'); iso(ax,[(d,'#e0b85a'),(c,'#2a9d8f')],(150,235,205),120,el,az,lab)
ax=fig.add_subplot(2,4,5); draw(ax,d,'top','top',grid=5)
ax=fig.add_subplot(2,4,6); draw(ax,d,'side','side',grid=5)
ax=fig.add_subplot(2,4,7); draw(ax,d,'front','front',grid=2)
ax=fig.add_subplot(2,4,8,projection='3d'); iso(ax,[(d,'#e0b85a')],(150,235,208),120,15,-90,'front')
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=70)
