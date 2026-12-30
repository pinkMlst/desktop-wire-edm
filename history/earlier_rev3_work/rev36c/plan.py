import sys; sys.path.insert(0,'project files'); sys.path.insert(0,'project files')
import proto2 as Q
import build_rev3 as B, numpy as np
from r3_lib import *
from build_rev3 import _ccw
from manifold3d import Manifold, OpType
from shapely.geometry import Polygon, Point

def slab(poly, y):
    cs=CrossSection([_ccw(poly)])
    return Manifold.extrude(cs, 0.02).rotate([-90,0,0]).scale([1,1,-1]).translate([0,y,0])

def rounded_top():
    ys=list(np.arange(189.0, 292.0, 0.30)); ys.append(292.0)
    slabs=[slab(Q.section(float(y)), float(y)) for y in ys]
    parts=[Manifold.batch_hull([a,b]) for a,b in zip(slabs[:-1], slabs[1:])]
    k=Manifold.batch_boolean(parts, OpType.Add)
    m=B.build_08d()
    zone=box(100,200,189.0,293,150,260)
    return (m ^ zone ^ k) + (m - zone), m

def plan_shape(r=3.0, rc=3.0):
    foot = [(126,292),(126,284.2),(135.8,284.2),(135.8,250.2),(130,244.5),(130,213),(138,205),(138,179.5),(162,179.5),(162,189),(162,205),(170,213),(170,284),(174,284),(174,292)]
    P=Polygon(foot)
    R=P.buffer(-r, join_style=1, quad_segs=16).buffer(r, join_style=1, quad_segs=16)
    # concave fillets: remove material by cutting a disk difference? 
    # For a concave corner, the fillet is the area between the corner and an arc.
    # Cut = square corner region minus the fillet disk? Standard: subtract the region outside the arc.
    # Use: corner disk of radius rc centered at the offset center, subtract the part of the disk that is outside the polygon? 
    # Simpler: for concave corner, union the polygon with a fillet? That adds.
    # Removal fillet at concave corner: subtract (circle centered at fillet center) intersected with outside? 
    return P, R

if __name__=='__main__':
    d2,m=rounded_top()
    P,R=plan_shape(3.0)
    prism=Manifold.extrude(CrossSection([_ccw(list(R.exterior.coords))]), 80).translate([0,0,170])
    d3=d2 ^ prism
    print('vol', round(m.volume(),1), round(d2.volume(),1), round(d3.volume(),1), 'added', round((d3-m).volume(),4))
    from r3_lib import to_tm
    tm=to_tm(d3)
    tm.export('project files')
    print('wt', tm.is_watertight, 'bodies', len(tm.split(only_watertight=False)), 'bounds', np.round(d3.bounding_box(),2))
