
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
d=B.build_08d()
print('arm crown')
prev=None
for y in np.arange(184.0, 230.0, 0.5):
    zmax=None
    for z in np.arange(230.0, 190.0, -0.05):
        hit=d ^ B.box(149.9,150.1,y-0.04,y+0.04,z-0.02,z+0.02)
        if hit.volume()>1e-9:
            zmax=z
            break
    slope=None if prev is None or zmax is None else (zmax-prev)/0.5
    print(f'Y {y:6.2f} Z {zmax} slope {slope}')
    prev=zmax
