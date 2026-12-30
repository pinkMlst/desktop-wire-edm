import sys; sys.path.insert(0,'project files')
import numpy as np
import enclosure37_unified as E
from manifold3d import Manifold
b=E.build_base(); l=E.build_lid()
print('lid bounds', np.round(E.to_tm(l).bounds,3).tolist(), 'RIM', E.RIM, 'Y_LID', E.Y_LID)
def sl(m, axis, v, name):
    cs = m.slice(v) if axis=='y' else (m.rotate([0,-90,0]).slice(v) if axis=='z' else m.rotate([90,0,0]).slice(v))
    print(name)
    for p in cs.to_polygons():
        p=np.array(p); print('  ', np.round([p[:,0].min(),p[:,1].min(),p[:,0].max(),p[:,1].max()],2).tolist(), 'area', round(abs(float(__import__('shapely').geometry.Polygon(p).area)),1) if len(p)>2 else 0)
# slice along Y: manifold slice(z) cuts perpendicular to z in its own coords. Use trim instead.
def cut(m, ax, v, eps=0.01):
    big=200
    if ax=='y': return m ^ E.box(-big,big,v,v+eps,-big,big)
    if ax=='z': return m ^ E.box(-big,big,-big,big,v,v+eps)
    return m ^ E.box(v,v+eps,-big,big,-big,big)
def show(m, name, a, b_):
    t=E.to_tm(m)
    if len(t.faces)==0: print(name,'empty'); return
    comps=t.split(only_watertight=False)
    print(name, len(comps))
    for c in comps:
        bb=c.bounds
        print('   ', np.round([bb[0][a],bb[0][b_],bb[1][a],bb[1][b_]],2).tolist(), round(c.volume,2))
show(cut(b,'y',346), 'base Y=346 (X,Z)',0,2)
show(cut(l,'y',380.0), 'lid Y=380 plate (X,Z)',0,2)
show(cut(l,'y',379.0), 'lid Y=379 (X,Z)',0,2)
show(cut(l,'y',370.0), 'lid Y=370 (X,Z)',0,2)
show(cut(l,'x',74.0), 'lid X=74 (Y,Z)',1,2)
show(cut(b,'z',141.4), 'base Z=141.4 (X,Y)',0,1)
show(cut(b,'x',85.0), 'base X=85 mount (Y,Z)',1,2)
