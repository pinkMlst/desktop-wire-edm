import sys; sys.path.insert(0,'project files')
import numpy as np
import enclosure37_unified as E
b=E.build_base(); l=E.build_lid()
def cut(m, ax, v, eps=0.01):
    big=400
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
        print('   ', np.round([bb[0][a],bb[0][b_],bb[1][a],bb[1][b_]],2).tolist(), round(c.volume,3))
for y in (376.5,377.5,379.5,379.9,380.1,381.0,381.3,381.5):
    show(cut(l,'y',y), 'lid Y=%s (X,Z) logic bay'%y,0,2)
for x in (70,72,74,76.5,77.5):
    show(cut(l,'x',x), 'lid X=%s (Y,Z)'%x,1,2)
show(cut(l,'z',83.0), 'lid Z=83 (X,Y)',0,1)
