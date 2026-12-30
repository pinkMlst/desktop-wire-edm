import sys; sys.path.insert(0,'project files'); sys.path.insert(0,'project files')
import proto as P
import build_rev3 as B
import numpy as np
from r3_lib import *
from build_rev3 import _ccw

def slab(poly, y):
    cs=CrossSection([_ccw(poly)])
    return Manifold.extrude(cs, 0.02).rotate([-90,0,0]).scale([1,1,-1]).translate([0,y,0])

def keep_solid(step=0.5, yb=206.0, b_end=5.0, y_start=189.0):
    P.b_of = lambda y, yb=yb, b_end=b_end: (17.15 if y<=189 else (b_end if y>=yb else 17.15+(b_end-17.15)*P.sm((y-189)/(yb-189))))
    ys=list(np.arange(y_start, 292.0, step))
    if ys[-1] < 292.0: ys.append(292.0)
    slabs=[slab(P.section(float(y)), float(y)) for y in ys]
    # extend last to cover rear face
    parts=[]
    for a,b in zip(slabs[:-1], slabs[1:]):
        parts.append(Manifold.batch_hull([a,b]))
    # front of keep: before y_start, use the start section extruded backward? We'll only apply cut behind y_start
    k=Manifold.batch_boolean(parts, __import__("manifold3d").OpType.Add)  # union?
    return k

if __name__=='__main__':
    import time
    t=time.time()
    k=keep_solid()
    print('keep', np.round(k.bounding_box(),2), 'vol', k.volume(), 't', time.time()-t)
    d=B.build_08d()
    # apply only behind Y 189
    zone=box(100,200,189.0,293,150,260)
    d2=(d ^ zone ^ k) + (d - zone)
    print('vol', d.volume(), '->', d2.volume(), 'added', (d2-d).volume(), 'removed', (d-d2).volume())
    print('bounds', np.round(d2.bounding_box(),2))
    print('bodies', len(d2.decompose()))
    from r3_lib import to_tm
    tm=to_tm(d2)
    tm.export('project files')
    print('wt', tm.is_watertight, 'bodies', len(tm.split(only_watertight=False)))
