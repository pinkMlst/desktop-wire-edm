import trimesh, numpy as np
P='project files'
t=trimesh.load(P+'prototype_thin_abs_enclosure_lid_x1_world.stl',force='mesh')
v=t.vertices
m=(np.abs(v[:,0]-74)<7)&(((np.abs(v[:,2]-124)<7))|((np.abs(v[:,2]-83)<7)))
vv=v[m]
# radial distances from axis
for z in (124,83):
    s=vv[np.abs(vv[:,2]-z)<7]
    r=np.sqrt((s[:,0]-74)**2+(s[:,2]-z)**2)
    print(z, sorted(set(np.round(r,2))), 'Y', sorted(set(np.round(s[:,1],2))))
