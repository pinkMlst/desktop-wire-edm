import sys; sys.path.insert(0,"project files")
from iso import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh
d=trimesh.load(sys.argv[1])
fig=plt.figure(figsize=(20,14))
views=[
 ((150,236,208),120,89,-90,'top'),
 ((150,210,210),70,75,-90,'top front'),
 ((150,280,215),60,75,-90,'top rear'),
 ((150,236,208),120,0,-90,'side'),
 ((150,210,205),60,20,-150,'shoulder left'),
 ((150,210,205),60,20,-30,'shoulder right'),
]
for k,(c,span,el,az,lab) in enumerate(views):
    ax=fig.add_subplot(2,3,k+1,projection='3d'); iso(ax,[(d,'#e0b85a')],c,span,el,az,lab)
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=100)
