
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
xs=np.arange(138.0, 162.01, 1.0)
print('Y slices, columns X 138..162')
for y in (179.6, 180.0, 180.3, 180.6, 181.0, 181.4, 181.8, 182.2, 182.6, 183.0):
    print('Y', y)
    for z in (186.0, 184.0, 182.0, 180.5, 178.0, 174.0, 170.0, 166.0, 160.0, 140.0, 110.0, 102.0, 99.0):
        row=[]
        for x in xs:
            hit = m ^ B.box(x-0.04,x+0.04,y-0.04,y+0.04,z-0.04,z+0.04)
            row.append('#' if hit.volume()>1e-7 else '.')
        print(f'  z{z:6.1f} '+''.join(row))
