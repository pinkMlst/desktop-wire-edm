
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
xs=np.arange(138.0, 162.01, 0.5)
print('cols X 138..162 step 0.5')
for z in (103.0, 101.5, 100.0, 98.5):
  print('Z', z)
  for y in np.arange(178.0, 184.01, 0.5):
    row=[]
    for x in xs:
        hit=m ^ B.box(x-0.04,x+0.04,y-0.04,y+0.04,z-0.04,z+0.04)
        row.append('#' if hit.volume()>1e-8 else '.')
    print(f'  y{y:5.1f} '+''.join(row))
