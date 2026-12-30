import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import *
base=E.build_base(); lid=E.build_lid()
for nm,m,rot in (('base',base,np.pi/2),('lid',lid,-np.pi/2)):
    tm=to_tm(m)
    tm.apply_transform(trimesh.transformations.rotation_matrix(rot,[1,0,0]))  # base: +Y -> +Z ; lid: -Y -> +Z
    n=tm.face_normals; c=tm.triangles_center; a=tm.area_faces
    zmin=tm.bounds[0][2]
    down=(n[:,2] < -0.999) & (c[:,2] > zmin+0.01)
    steep=(n[:,2] < -0.71) & (n[:,2] > -0.999) & (c[:,2] > zmin+0.01)
    print(nm,'print height',round(tm.bounds[1][2]-zmin,2),'flat downward area',round(a[down].sum(),1),'steep>45 area',round(a[steep].sum(),1))
    if down.any():
        pts=c[down]; print('  heights', sorted(set(np.round(pts[:,2]-zmin,2)))[:20])
        for h in sorted(set(np.round(pts[:,2]-zmin,2))):
            sel=down & (np.abs(c[:,2]-zmin-h)<0.01)
            print('   h',h,'area',round(a[sel].sum(),1),'x',np.round(c[sel][:,0].min(),1),np.round(c[sel][:,0].max(),1),'y',np.round(c[sel][:,1].min(),1),np.round(c[sel][:,1].max(),1))
