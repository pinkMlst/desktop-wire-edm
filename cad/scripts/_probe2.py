
import sys; sys.path.insert(0,'project files')
import numpy as np, scene_rev3 as sc
from r3_lib import *
S=sc.build('plate')
a=sc.shifted(S['tank_rim'],260,56); b=sc.shifted(S['p09'],260,56)
i=a^b
print(i.volume(), np.array(i.bounding_box()).reshape(2,3).round(2).tolist())
a=sc.shifted(S['p03_X'],70,56); b=sc.shifted(S['p08'],70,56); i=a^b
print(i.volume(), np.array(i.bounding_box()).reshape(2,3).round(2).tolist())
# scan XW range for p03_X/p08 and rim/p09
for xw in range(60,100,2):
    v=(sc.shifted(S['p03_X'],xw,97)^sc.shifted(S['p08'],xw,97)).volume(); 
    w=(sc.shifted(S['p03_X'],xw,97)^sc.shifted(S['nutX_body'],xw,97)).volume()
    print(xw, round(v,2), round(w,2), end=' | ')
print()
for xw in range(240,262,2):
    v=(sc.shifted(S['tank_rim'],xw,97)^sc.shifted(S['p09'],xw,97)).volume(); u=(sc.shifted(S['p04_X'],xw,97)^sc.shifted(S['p08'],xw,97)).volume(); 
    print(xw, round(v,2), round(u,2), end=' | ')
