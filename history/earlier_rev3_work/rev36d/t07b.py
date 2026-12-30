import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
for var in ('plate','small'):
  sc = S.build(var)
  print('variant', var)
  for b in [(40,260,90,98.75,30,45),(40,56.2,90,230,30,45),(243.8,260,90,230,30,45),(40,260,218.75,235,30,45),
            (56.2,80,98.75,218.75,33,41.0),(220,243.8,98.75,218.75,33,41.0)]:
    out=[]
    for n,it in sc.items():
        if n.startswith('_') or n=='utable': continue
        bb=it.man.bounding_box()
        if bb[3]<b[0] or bb[0]>b[1] or bb[4]<b[2] or bb[1]>b[3] or bb[5]<b[4] or bb[2]>b[5]: continue
        v=(box(b[0],b[1],b[2],b[3],b[4],b[5])^it.man).volume()
        if v>0.01: out.append((n,round(v,1)))
    print(b,out)
