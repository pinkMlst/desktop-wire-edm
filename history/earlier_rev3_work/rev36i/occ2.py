
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
print('bounds', m.bounding_box())
ys=np.arange(178.0, 186.01, 0.25)
for x in (143.0, 150.0):
    print('X', x)
    print('      '+''.join(f'{y:5.2f}'[1:] for y in ys))
    for z in np.arange(188.0, 178.9, -0.5):
        row=[]
        for y in ys:
            hit = m ^ B.box(x-0.04,x+0.04,y-0.04,y+0.04,z-0.04,z+0.04)
            row.append('#' if hit.volume()>1e-7 else '.')
        print(f'{z:5.1f} '+''.join(f'  {c}  ' for c in row))
