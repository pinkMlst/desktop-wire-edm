
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
print('max Z of solid at each Y, for several X, and overall silhouette max Z')
ys=np.arange(168.0, 182.01, 0.25)
for y in ys:
    zs=[]
    for x in np.arange(138.2, 161.8, 0.6):
        zmax=None
        for z in np.arange(189.0, 160.0, -0.2):
            hit=m ^ B.box(x-0.05,x+0.05,y-0.05,y+0.05,z-0.05,z+0.05)
            if hit.volume()>1e-8:
                zmax=z
                break
        if zmax is not None:
            zs.append(zmax)
    print(f'Y {y:6.2f}  zmax {max(zs) if zs else None}')
