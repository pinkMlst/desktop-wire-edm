import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from iso import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import trimesh
d=trimesh.load(sys.argv[1])
fig=plt.figure(figsize=(24,16))
views=[
 ((150,200,210),55,35,-120,'nose blend left'),
 ((150,200,210),55,35,-60,'nose blend right'),
 ((150,215,215),50,70,-90,'nose top'),
 ((150,250,215),70,40,-140,'notch left'),
 ((150,285,215),60,35,-140,'rear flange left'),
 ((150,285,215),60,35,-40,'rear flange right'),
 ((150,288,215),55,15,90,'rear face'),
 ((150,240,210),120,80,-90,'top overall'),
]
for k,(c,span,el,az,lab) in enumerate(views):
    ax=fig.add_subplot(2,4,k+1,projection='3d'); iso(ax,[(d,'#e0b85a')],c,span,el,az,lab)
plt.tight_layout(); plt.savefig(sys.argv[2], dpi=85)
