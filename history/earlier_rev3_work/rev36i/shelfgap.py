
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
xs=np.arange(146.0, 152.01, 0.2)
print('x', ' '.join(f'{x:.1f}' for x in xs))
for y in np.arange(180.2, 181.21, 0.1):
    row=[]
    for x in xs:
        hit=m ^ B.box(x-0.03,x+0.03,y-0.03,y+0.03,183.5,184.5)
        row.append('#' if hit.volume()>1e-8 else '.')
    print(f'{y:.2f} '+''.join(row))
