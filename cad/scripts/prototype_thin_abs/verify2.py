import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import box, from_tm
P='project files'
pb=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_base_x1_world.stl',force='mesh'))
pl=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_lid_x1_world.stl',force='mesh'))
def vol(m): return float(m.volume())
# partitions thickness
for nm,(a,b) in (('A',E.P_A),('B',E.P_B)):
    c=(a+b)/2
    s = pb ^ box(c-3, c+3, 350, 360, 100, 110)
    bb = E.to_tm(s).bounds
    print('partition', nm, 'X', np.round(bb[:,0],2), 'thickness', round(bb[1][0]-bb[0][0],2))
# wall thickness probes
for nm, bx in (('left wall', box(50,70,350,360,100,110)), ('right wall', box(230,250,350,360,100,110)),
               ('top wall', box(95,97,350,360,140,150)), ('bottom wall', box(95,97,350,360,60,70)), ('back plate', box(95,97,335,350,100,110))):
    bb=E.to_tm(pb ^ bx).bounds
    ax = 0 if 'wall' in nm and ('left' in nm or 'right' in nm) else (2 if 'wall' in nm else 1)
    print(nm, np.round(bb[:,ax],2), 'thickness', round(bb[1][ax]-bb[0][ax],2))
bb=E.to_tm(pl ^ box(95,97,375,390,100,110)).bounds
print('lid plate Y', np.round(bb[:,1],2), 'thickness', round(bb[1][1]-bb[0][1],2))
# holes: lid screw holes filled? probe canonical hole centres
for (x,z) in E.LID_SCREWS:
    s = pl ^ box(x-0.2,x+0.2,E.RIM+0.1,E.RIM+0.7,z-0.2,z+0.2)
    print('lid screw hole', (x,z), 'filled' if vol(s)>0.9*0.4*0.6*0.4 else 'OPEN', round(vol(s),3))
for cx in E.COLC:
    for z in E.MOUNT_Z:
        s = pb ^ box(cx-0.2,cx+0.2,342.5,343.1,z-0.2,z+0.2)
        print('mount slot', (cx,z), 'open' if vol(s)<1e-6 else 'BLOCKED')
# board standoff pilots
lg,pw,un = E.board_holes()
for (x,z) in lg+pw+un:
    s = pb ^ box(x-0.2,x+0.2,E.BD_Y0-3,E.BD_Y0-1,z-0.2,z+0.2)
    print('standoff pilot', (round(x,2),round(z,2)), 'open' if vol(s)<1e-6 else 'BLOCKED', 'top', round(E.to_tm(pb ^ box(x-3.1,x+3.1,E.Y_IN+0.1,E.BD_Y0+1,z-3.1,z+3.1)).bounds[1][1],2))
# PWM hole
s = pb ^ box(E.PWM_X-0.2,E.PWM_X+0.2,E.PWM_Y-0.2,E.PWM_Y+0.2,145.3,145.9)
print('pwm hole open', vol(s)<1e-6)
# bus holes
for (nm,z) in E.BUS_POSTS:
    s = pl ^ box(E.BUS_X-0.2,E.BUS_X+0.2,E.RIM+0.1,E.RIM+0.7,z-0.2,z+0.2)
    print('bus hole', nm, 'open' if vol(s)<1e-6 else 'BLOCKED')
    s2 = pl ^ box(E.BUS_X+2.0,E.BUS_X+2.2,E.RIM+0.1,E.RIM+0.7,z-0.1,z+0.1)
    print('   counterbore filled', vol(s2)>0)
# ports: compare opening footprints by checking canonical void remains void
cb=E.build_base()
for k,p in E.PORTS.items():
    print('port', k, p['wall'], 'c', p['c'], 'w', p['w'])
# lid vs base: lip clearance: lip outer faces
print('lip outer X', E.IX0+0.3, E.IX1-0.3, 'cavity', E.IX0, E.IX1)
# print orientation bed contact
for f in ('prototype_thin_abs_enclosure_base_x1.stl','prototype_thin_abs_enclosure_lid_x1.stl'):
    t=trimesh.load(P+f,force='mesh')
    z0=t.bounds[0][2]
    bed = t.triangles[(np.abs(t.triangles[:,:,2]-z0)<1e-4).all(axis=1)]
    area = sum(abs(np.cross(tr[1]-tr[0], tr[2]-tr[0])[2])/2 for tr in bed)
    print(f, 'bounds', np.round(t.bounds,2).tolist(), 'bed contact area mm2', round(area,1), 'watertight', t.is_watertight, 'bodies', t.body_count)
