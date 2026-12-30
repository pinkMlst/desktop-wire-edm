
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
xs=np.arange(138.0, 162.01, 0.5)
for z0,z1,name in ((180.2,187.8,'shelf'),(168,179.5,'stem'),(98.2,103.2,'boss')):
    print('===', name)
    for y in np.arange(179.0, 183.51, 0.25):
        row=[]
        for x in xs:
            hit=m ^ B.box(x-0.04,x+0.04,y-0.04,y+0.04,z0,z1)
            row.append('#' if hit.volume()>1e-6 else '.')
        print(f'y{y:6.2f} '+''.join(row))
