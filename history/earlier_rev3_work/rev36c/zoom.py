import sys; sys.path.insert(0,"project files")
from iso import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh
d=trimesh.load(sys.argv[1])
fig=plt.figure(figsize=(22,12))
views=[
 ((150,192,204),36,18,-90,'nose from front low'),
 ((150,192,204),36,40,-130,'nose blend'),
 ((150,192,204),36,55,-90,'nose from above'),
 ((150,192,204),36,12,0,'nose from right'),
 ((148,270,220),55,30,-150,'notch'),
 ((150,286,215),48,25,-30,'flange right'),
]
for k,(c,span,el,az,lab) in enumerate(views):
    ax=fig.add_subplot(2,3,k+1,projection='3d'); iso(ax,[(d,'#e0b85a')],c,span,el,az,lab)
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=100)
