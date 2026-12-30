
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
m=B.build_08c()
fig,axs=plt.subplots(2,3,figsize=(15,9))
planes=[('x',143.0),('x',146.0),('x',150.0),('z',184.0),('z',170.0),('z',101.0)]
for ax,(kind,val) in zip(axs.ravel(), planes):
    if kind=='x':
        ys=np.linspace(164,190,260); zs=np.linspace(96,189,280)
        img=np.zeros((len(zs), len(ys)))
        for i,z in enumerate(zs):
            for j,y in enumerate(ys):
                hit=m ^ B.box(val-0.03,val+0.03,y-0.03,y+0.03,z-0.03,z+0.03)
                img[i,j]=1 if hit.volume()>1e-8 else 0
        ax.imshow(img, origin='lower', extent=[ys[0],ys[-1],zs[0],zs[-1]], cmap='Greens', aspect='equal')
        ax.set_xlim(186,164); ax.set_title(f'X={val}')
    else:
        xs=np.linspace(136,164,200); ys=np.linspace(164,200,220)
        img=np.zeros((len(ys), len(xs)))
        for i,y in enumerate(ys):
            for j,x in enumerate(xs):
                hit=m ^ B.box(x-0.03,x+0.03,y-0.03,y+0.03,val-0.03,val+0.03)
                img[i,j]=1 if hit.volume()>1e-8 else 0
        ax.imshow(img, origin='lower', extent=[xs[0],xs[-1],ys[0],ys[-1]], cmap='Greens', aspect='equal')
        ax.set_title(f'Z={val}')
    ax.grid(True, alpha=0.3)
fig.tight_layout(); fig.savefig('project files', dpi=120)
print('saved')
