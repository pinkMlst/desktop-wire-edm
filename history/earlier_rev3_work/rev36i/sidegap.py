
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
ys=np.arange(178.0, 184.01, 0.25)
print('projected occupancy, any X')
print('     '+''.join(f'{y:5.2f}'[-4:] for y in ys))
for z in np.arange(188.0, 160.0, -1.0):
    row=[]
    for y in ys:
        solid=False
        for x in np.arange(138.2, 161.8, 0.4):
            hit=m ^ B.box(x-0.05,x+0.05,y-0.04,y+0.04,z-0.05,z+0.05)
            if hit.volume()>1e-8:
                solid=True
                break
        row.append('#' if solid else '.')
    print(f'{z:5.1f} '+''.join(f' {c}  ' for c in row))
