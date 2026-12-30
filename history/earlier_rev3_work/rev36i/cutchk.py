
import sys, math
sys.path.insert(0,'project files')
import numpy as np, build_rev3 as B
from build_rev3 import prism_yz, XC
th_end = math.radians(48.0)
p3 = np.array([175.0 - 7.0 * math.sin(th_end), 175.0 + 7.0 * math.cos(th_end)])
tang = np.array([-math.cos(th_end), -math.sin(th_end)])
p0 = np.array([180.5, 188.0])
p1 = np.array([177.6, 188.0])
p2 = p3 - tang * 4.2
ts = np.linspace(0.0, 1.0, 48)
bez = [((1-t)**3)*p0 + 3*((1-t)**2)*t*p1 + 3*(1-t)*(t**2)*p2 + (t**3)*p3 for t in ts]
corner = [(float(p3[0]), 188.0), (180.5, 188.0)] + [(float(q[0]), float(q[1])) for q in bez[1:]]
cut = prism_yz(corner, XC - 12.2, XC - 2.4)
print('cut bounds', cut.bounding_box(), 'vol', cut.volume())
print('p3', p3)
# sample cut
for y,z in [(178,187),(176,186),(174,184),(172,183),(170,181),(175,186),(175,183)]:
    hit = cut ^ B.box(142.9,143.1,y-0.05,y+0.05,z-0.05,z+0.05)
    print(y,z,'cut' if hit.volume()>1e-8 else 'no')
