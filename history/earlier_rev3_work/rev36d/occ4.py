import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
sc = S.build()
names = [n for n in sc if not n.startswith('_')]
def hits(b):
    out=[]
    for n in names:
        bb = sc[n].man.bounding_box()
        if bb[3]<b[0] or bb[0]>b[3] or bb[4]<b[1] or bb[1]>b[4] or bb[5]<b[2] or bb[2]>b[5]: continue
        v=(box(*b) ^ sc[n].man).volume()
        if v>0.01: out.append((n, round(v,1)))
    return out
for b in [
 (160.2,174.0,282.0,291.9,120.0,187.5),
 (160.2,176.0,282.0,291.9,120.0,187.5),
 (139.6,174.0,286.6,291.9,174.0,187.5),
 (139.6,174.0,283.0,291.9,183.5,187.5),
 (160.2,174.0,292.0,300.0,120.0,187.5),
 (160.2,174.0,300.0,314.0,120.0,187.5),
]:
    print(b, hits(b))
# p09 right edge
print('p09 bb', sc['p09'].man.bounding_box())
