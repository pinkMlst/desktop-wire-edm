
import math, numpy as np
th_end = math.radians(48.0)
p3 = np.array([175.0 - 7.0 * math.sin(th_end), 175.0 + 7.0 * math.cos(th_end)])
tang = np.array([-math.cos(th_end), -math.sin(th_end)])
p0 = np.array([180.5, 188.0])
p1 = np.array([177.6, 188.0])
p2 = p3 - tang * 4.2
print('p3', p3, 'tang', tang)
for t in np.linspace(0,1,25):
    q=((1-t)**3)*p0 + 3*((1-t)**2)*t*p1 + 3*(1-t)*(t**2)*p2 + (t**3)*p3
    y,z=float(q[0]), float(q[1])
    dy=y-175.0
    if abs(dy)<=7:
        zc=175.0+math.sqrt(max(0,49-dy*dy))
    else:
        zc=None
    print(f't {t:.2f} y {y:.3f} z {z:.3f} circle_top {zc}')
