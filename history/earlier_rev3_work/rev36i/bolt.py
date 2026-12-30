
import sys
sys.path.insert(0,'project files')
import scene_rev3 as S
sc=S.build('plate')
b=sc['bolt_F3'].man
c=sc['p08c'].man
print('overlap', (b^c).volume())
print('bolt bounds', b.bounding_box())
print('holder bounds', c.bounding_box())
