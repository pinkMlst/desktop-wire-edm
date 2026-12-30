import sys; sys.path.insert(0,'project files')
import numpy as np
import enclosure37_unified as E
b=E.build_base(); l=E.build_lid()
print('Y_IN',E.Y_IN,'BD_Y0',E.BD_Y0)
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
show(cut(b,'y',341), 'base Y=341 back plate (X,Z)',0,2)
show(cut(b,'x',150), 'base X=150 (Y,Z)',1,2)
show(cut(b,'z',76), 'base Z=76 mount (X,Y)',0,1)
show(cut(b,'x',118.6), 'base X=118.6 partition A (Y,Z)',1,2)
show(cut(l,'y',382.5), 'lid Y=382.5 plate (X,Z)',0,2)
show(cut(l,'x',74.0), 'lid X=74 (Y,Z)',1,2)
show(cut(l,'z',124.0), 'lid Z=124 bus (X,Y)',0,1)
show(cut(l,'z',103.5), 'lid Z=103.5 divider (X,Y)',0,1)
show(cut(l,'x',70.0), 'lid X=70 xstep tab (Y,Z)',1,2)
show(cut(l,'x',85.0), 'lid X=85 pwm tab (Y,Z)',1,2)
show(cut(b,'z',146.5), 'base Z=146.5 top wall (X,Y)',0,1)
show(cut(b,'x',106.5), 'base X=106.5 pot (Y,Z)',1,2)
