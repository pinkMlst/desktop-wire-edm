import sys; sys.path.insert(0,'project files')
import numpy as np, trimesh, pickle
from shaded_edges_render import render_shaded_edges
P='project files'
base=trimesh.load(P+'prototype_thin_abs_enclosure_base_x1_world.stl',force='mesh')
lid=trimesh.load(P+'prototype_thin_abs_enclosure_lid_x1_world.stl',force='mesh')
CB='#e8914f'; CL='#f3c08e'
HWC={'pwm_pcb':'#c92a2a','pwm_parts':'#2b8a3e','pwm_yellow':'#f2c230','pwm_shaft':'#ced4da','pwm_nut':'#adb5bd'}
hw=[dict(mesh=trimesh.load(P+'hw/'+n+'.stl',force='mesh'), color=c) for n,c in HWC.items()]
panels={}
panels['base_iso'] = render_shaded_edges([dict(mesh=base,color=CB)], 55, 28, px_per_mm=9)
panels['lid_iso'] = render_shaded_edges([dict(mesh=lid,color=CL)], 125, -28, px_per_mm=9)
panels['base_front'] = render_shaded_edges([dict(mesh=base,color=CB)], 90, 0, px_per_mm=9)
panels['lid_inside'] = render_shaded_edges([dict(mesh=lid,color=CL)], -90, 0, px_per_mm=9)
panels['top'] = render_shaded_edges([dict(mesh=base,color=CB)] + hw, 0, 90, px_per_mm=9)
panels['rear'] = render_shaded_edges([dict(mesh=base,color=CB)], -90, 0, px_per_mm=9)
out={}
for k,(im,info) in panels.items():
    im.save(P+'panel_'+k+'.png'); out[k]=info; print(k, im.size)
pickle.dump(out, open(P+'infos.pkl','wb'))
