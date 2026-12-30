import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from manifold3d import Manifold
from r3_lib import box, cyl_y, cyl_z, from_tm
P='project files'
pb=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_base_x1_world.stl',force='mesh'))
pl=from_tm(trimesh.load(P+'prototype_thin_abs_enclosure_lid_x1_world.stl',force='mesh'))
cb=E.build_base(); cl=E.build_lid()
def vol(m): return float(m.volume())
def cut(m, ax, v, eps=0.01):
    big=400
    if ax=='y': return m ^ box(-big,big,v,v+eps,-big,big)
    if ax=='z': return m ^ box(-big,big,-big,big,v,v+eps)
    return m ^ box(v,v+eps,-big,big,-big,big)
def show(m, name, a, b_):
    t=E.to_tm(m)
    if len(t.faces)==0: print(name,'empty'); return
    comps=t.split(only_watertight=False)
    print(name, len(comps), ' '.join(str(np.round([c.bounds[0][a],c.bounds[0][b_],c.bounds[1][a],c.bounds[1][b_]],2).tolist()) for c in comps))
print('== base slices')
show(cut(pb,'y',343.0),'base Y=343.0 back plate (X,Z)',0,2)
show(cut(pb,'y',344.5),'base Y=344.5 pads (X,Z)',0,2)
show(cut(pb,'y',347.0),'base Y=347 standoffs (X,Z)',0,2)
show(cut(pb,'x',118.6),'base X=118.6 partition A (Y,Z)',1,2)
show(cut(pb,'z',146.0-0.4),'base top wall mid (X,Y)',0,1)
show(cut(pb,'x',106.5),'base X=106.5 pot (Y,Z)',1,2)
show(cut(pb,'z',141.4),'base Z=141.4 lid boss row (X,Y)',0,1)
print('== lid slices')
show(cut(pl,'y',381.8),'lid plate Y=381.8 (X,Z)',0,2)
show(cut(pl,'y',380.0),'lid lip Y=380.0 (X,Z)',0,2)
show(cut(pl,'y',370.0),'lid Y=370 (X,Z)',0,2)
show(cut(pl,'x',74.0),'lid X=74 bus (Y,Z)',1,2)
show(cut(pl,'z',103.5),'lid Z=103.5 divider (X,Y)',0,1)
show(cut(pl,'x',85.7),'lid X=85.7 pwm tab (Y,Z)',1,2)
show(cut(pl,'x',70.0),'lid X=70 xstep tab (Y,Z)',1,2)
# interior kept: canonical interior material must remain, except removed bosses
inner = box(E.IX0+0.001, E.IX1-0.001, E.Y_IN+0.001, E.RIM+5, E.IZ0+0.001, E.IZ1-0.001)
lost = (cb ^ inner) - pb
# exclude partition thinning and bosses
for c in (sum(E.P_A)/2, sum(E.P_B)/2):
    lost -= box(c-1.3, c+1.3, E.Y_IN-1, E.PART_TOP+0.01, E.IZ0-1, E.IZ1+1)
for (x,z) in E.LID_SCREWS:
    lost -= cyl_y(E.LID_BOSS_D+0.3, E.Y_IN-1, E.RIM+1, x, z, 48)
print('base interior material lost besides partitions/bosses mm3', round(vol(lost),3))
innerl = box(E.IX0+0.001, E.IX1-0.001, 360, E.RIM-0.001, E.IZ0+0.001, E.IZ1-0.001)
lostl = (cl ^ innerl) - pl
for c in (sum(E.P_A)/2,): pass
lostl -= box(E.IX0+1.1-0.01, E.IX1-1.1+0.01, E.RIM-2.2, E.RIM, E.IZ0, E.IZ1) - box(E.IX0+2.31, E.IX1-2.31, 350, E.RIM+1, E.IZ0+2.31, E.IZ1-2.31)  # lip thinning zone (ring)
lostl -= box(60, 120, 360, E.RIM, 100, 107)  # divider thinning
lostl -= box(83, 87.5, 360, E.RIM, 123, 137); lostl -= box(114, 118, 360, E.RIM, 123, 137)  # pwm tabs thinning
for (_, z) in E.BUS_POSTS:
    lostl -= cyl_y(E.BUS_BOSS_D+0.4, 370, E.RIM, E.BUS_X, z, 64)
print('lid interior material lost besides intended thinning mm3', round(vol(lostl),3))
if vol(lostl) > 0.01:
    t=E.to_tm(lostl)
    for c in t.split(only_watertight=False): print('   lost', round(c.volume,2), np.round(c.bounds,2).tolist())
# added material outside canonical? prototype should be subset of canonical except pads
added_b = pb - cb
print('base material outside canonical (pads) mm3', round(vol(added_b),2))
t=E.to_tm(added_b)
for c in t.split(only_watertight=False): print('   add', round(c.volume,1), np.round(c.bounds,2).tolist())
added_l = pl - cl
print('lid material outside canonical (filled screw holes/counterbores) mm3', round(vol(added_l),2))
t=E.to_tm(added_l)
for c in t.split(only_watertight=False): print('   add', round(c.volume,1), np.round(c.bounds,2).tolist())
# fit: lid vs base overlap
print('lid/base overlap mm3', round(vol(pb ^ pl),3))
# hardware collisions
hw = E.pwm_hardware(); bh = E.busbar_hardware()
for nm,(m,_,_) in list(hw.items())+list(bh.items()):
    print('overlap', nm, 'base', round(vol(m ^ pb),2), 'lid', round(vol(m ^ pl),2))
# PWM nut seating on 0.8 wall
sh = IZ1 = E.IZ1
thread_top = (E.IZ1 - 0.4) + E.PWM_THREAD_L
print('pot thread from shoulder', E.IZ1-0.4, 'to', thread_top, '; wall outer', 146.0, '; thread past wall', round(thread_top-146.0,2), '; past washer+nut 2.4:', round(thread_top-146.0-2.4,2))
