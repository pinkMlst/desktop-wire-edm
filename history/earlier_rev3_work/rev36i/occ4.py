
import sys
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
m=B.build_08c()
for x in (140.0, 143.0, 146.5, 148.0):
  for y,z in [(174,184),(173,183),(172,182.5),(175,184),(176,186),(178,187),(171,181),(169.9,180)]:
    hit=m ^ B.box(x-0.05,x+0.05,y-0.05,y+0.05,z-0.05,z+0.05)
    print(f'x{x} y{y} z{z}', 'solid' if hit.volume()>1e-8 else 'empty')
