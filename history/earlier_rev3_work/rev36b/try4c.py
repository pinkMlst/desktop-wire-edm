import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('project files').read().split('fig = plt.figure')[0])
from iso import *
import matplotlib; matplotlib.use("Agg")
fig = plt.figure(figsize=(22,11))
views=[(28,-125,'iso front-left'),(22,-55,'iso front-right'),(-35,-110,'iso from below'),(5,-90,'front')]
crop=([0,1,0],[0,212,0])
for k,(el,az,lab) in enumerate(views):
    ax=fig.add_subplot(2,4,k+1,projection='3d')
    iso(ax, [(d,'#e0b85a'),(c0,'#2a9d8f')], (150,190,160), 62, el, az, 'no lip: '+lab, crop=crop)
    ax=fig.add_subplot(2,4,4+k+1,projection='3d')
    iso(ax, [(d2,'#e0b85a'),(c0,'#2a9d8f')], (150,190,160), 62, el, az, 'with seat lip: '+lab, crop=crop)
plt.tight_layout(); plt.savefig('_rev36b/try4c.png', dpi=85)
