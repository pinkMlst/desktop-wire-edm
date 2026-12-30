
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
ys=np.arange(176.0, 192.01, 0.5)
print('X=150 stem')
print('     '+''.join(f'{y:5.1f}' for y in ys))
for z in [188,186,184,182,180,178,176,174,172,170,168,166,160,150,140,130,120,110,106,104,102,100,98.5]:
    row=[]
    for y in ys:
        hit=m ^ B.box(149.95,150.05,y-0.04,y+0.04,z-0.04,z+0.04)
        row.append('#' if hit.volume()>1e-8 else '.')
    print(f'{z:5.1f} '+''.join(f'  {c}  ' for c in row))
print('X=146')
for z in [180,170,150,120,104,102,100]:
    row=[]
    for y in ys:
        hit=m ^ B.box(145.95,146.05,y-0.04,y+0.04,z-0.04,z+0.04)
        row.append('#' if hit.volume()>1e-8 else '.')
    print(f'{z:5.1f} '+''.join(f'  {c}  ' for c in row))
