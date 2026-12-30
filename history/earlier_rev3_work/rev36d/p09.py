import sys
sys.path.insert(0, 'project files')
import scene_rev3 as S
from r3_lib import *
import numpy as np
sc = S.build('plate')
m = sc['p09'].man
for y in (282, 283.5, 285, 287, 289, 291):
    s = m ^ box(130,170,y,y+0.05,120,160)
    if s.volume()>0: print('p09 Y', y, np.round(s.bounding_box(),2))
for x in (140.5, 145, 150, 155, 159.5):
    s = m ^ box(x, x+0.05, 275, 292, 120, 160)
    if s.volume()>0: print('p09 X', x, np.round(s.bounding_box(),2))
