
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
m=B.build_08c()
d=B.build_08d()
fig,axs=plt.subplots(1,3,figsize=(15,6))
bands=[(180,188.1,'shelf'),(104,180,'stem'),(97,104,'boss')]
xs=np.linspace(136,164,180)
ys=np.linspace(162,210,240)
for ax,(z0,z1,name) in zip(axs,bands):
    img=np.zeros((len(ys),len(xs)))
    for i,y in enumerate(ys):
        for j,x in enumerate(xs):
            hit=m ^ B.box(x-0.06,x+0.06,y-0.06,y+0.06,z0,z1)
            img[i,j]=1 if hit.volume()>1e-6 else 0
    ax.imshow(img, origin='lower', extent=[xs[0],xs[-1],ys[0],ys[-1]], cmap='Greens', aspect='equal', alpha=0.85)
    # arm outline via occupancy of arm bottom
    imgd=np.zeros_like(img)
    for i,y in enumerate(ys):
        for j,x in enumerate(xs):
            hit=d ^ B.box(x-0.06,x+0.06,y-0.06,y+0.06,188,189)
            imgd[i,j]=1 if hit.volume()>1e-6 else 0
    ax.contour(xs, ys, imgd, levels=[0.5], colors='blue', linewidths=1.0)
    ax.set_title(name); ax.grid(True, alpha=0.3)
    ax.set_xlim(134,166); ax.set_ylim(162,210)
fig.tight_layout(); fig.savefig('project files', dpi=120)
print('ok')
