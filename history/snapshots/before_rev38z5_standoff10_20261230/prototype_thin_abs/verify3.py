import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import box, from_tm
P='project files'
pb=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_base_x1_world.stl',force='mesh'))
pl=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_lid_x1_world.stl',force='mesh'))
cb=E.build_base(); cl=E.build_lid()
def vol(m): return float(m.volume())
# ports: probe just inside each wall opening near the rim
probes = {
 'xstep': box(70-5,70+5, 380.5,381.3, 145.3,145.9),
 'xhar': box(150-5,150+5, 380.5,381.3, 145.3,145.9),
 'pwr': box(118.6-10,118.6+10, 380.5,381.3, 64.1,64.7),
 'usb': box(217.1-9,217.1+9, 380.5,381.3, 64.1,64.7),
 'ystep': box(237.3,237.9, 380.5,381.3, 86-2.5,86+2.5),
}
for k,pr in probes.items():
    print('port', k, 'canonical void' if vol(cb^pr)<1e-6 else 'canon solid', '| proto void' if vol(pb^pr)<1e-6 else '| proto solid')
# vents in lid
for i in range(6):
    x = E.PB[0] + 6.0 + i*7.6
    pr = box(x-1.0,x+1.0,381.5,382.1,100,110)
    print('power vent', i, 'open' if vol(pl^pr)<1e-6 else 'closed', 'canon', 'open' if vol(cl^pr)<1e-6 else 'closed')
for x in E.UNO_VENT_X:
    pr = box(x-1.0,x+1.0,381.5,382.1,100,104)
    print('uno vent', x, 'open' if vol(pl^pr)<1e-6 else 'closed', 'canon', 'open' if vol(cl^pr)<1e-6 else 'closed')
# pinch tab gaps: tab tip Y vs notch floor
for (k,u0,u1,tip) in E.PINCH_TABS:
    print('pinch tab', k, 'tip', tip, 'u', round(u0,2), round(u1,2))
