import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
for var in ('plate','small'):
  sc = S.build(var)
  print('variant', var)
  for b in [(72.2,80,98.75,218.75,30,70),(220,227.8,98.75,218.75,30,70),(56.2,243.8,114.75,118.5,30,70),
            (56.2,80,98.75,120,41,70),(220,243.8,98.75,120,41,70)]:
    out=[]
    for n,it in sc.items():
        if n.startswith('_') or n=='utable': continue
        bb=it.man.bounding_box()
        if bb[3]<b[0] or bb[0]>b[1] or bb[4]<b[2] or bb[1]>b[3] or bb[5]<b[4] or bb[2]>b[5]: continue
        v=(box(b[0],b[1],b[2],b[3],b[4],b[5])^it.man).volume()
        d = it.man.bounding_box()
        out.append((n,round(v,1), [round(float(q),1) for q in d]))
    print(b,out)
