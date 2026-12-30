
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
for x in (143.0, 150.0, 156.0):
    print('X', x)
    ys=np.arange(169.0, 182.01, 0.5)
    for z in np.arange(188.0, 179.4, -0.5):
        row=[]
        for y in ys:
            hit = m ^ B.box(x-0.05,x+0.05,y-0.05,y+0.05,z-0.05,z+0.05)
            row.append('#' if hit.volume()>1e-6 else '.')
        print(f'{z:5.1f} '+''.join(row))
    print('      '+''.join(str(int(y)%10) for y in ys))
