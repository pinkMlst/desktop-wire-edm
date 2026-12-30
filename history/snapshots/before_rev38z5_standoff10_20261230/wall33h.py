import sys; sys.path.insert(0,"project files")
import numpy as np, build_rev3 as B
from r3_lib import *
from shapely.geometry import Polygon, Point
cy=B.CY0
def sect(man, axis, v):
    tm=to_tm(man)
    n=[0,0,0]; n[axis]=1; o=[0,0,0]; o[axis]=v
    s=tm.section(n,o)
    cols=[i for i in range(3) if i!=axis]
    rings=[Polygon(np.asarray(e)[:,cols]).buffer(0) for e in s.discrete if len(e)>3]
    g=None
    for r in sorted(rings,key=lambda r:-r.area):
        if g is None: g=r
        elif g.contains(r.representative_point()): g=g.symmetric_difference(r).buffer(0)
        else: g=g.union(r)
    return g
def report(label, g, holes):
    out=[]
    for name,x,y,r in holes:
        c=Point(x,y)
        # distance from hole centre to material boundary minus radius = wall to nearest boundary (outer edge or another hole)
        d=g.boundary.distance(c)-r
        out.append((name,round(d,2)))
    print(label,out)
g=sect(B.build_05b(),1,cy-19)   # XZ plane through wall
report("r3_05b wall (X,Z)", g, [("bore",10,45,4.5),("top",10,53,1.7),("left",2,45,1.7),("right",18,45,1.7)])
g=sect(B.build_05b(),2,40.5)    # XY plane through foot
report("r3_05b foot (X,Y)", g, [("mgn X0",0,cy-10,1.7),("mgn X20",20,cy-10,1.7)])
g=sect(B.build_08e(),0,169)     # YZ plane through wall
report("r3_08e wall (Y,Z)", g, [("bore",YB,173,4.5),("top",YB,181,1.7),("left",YB-8,173,1.7),("right",YB+8,173,1.7)])
g=sect(B.build_08e(),2,168.5)
report("r3_08e foot (X,Y)", g, [("mgn YB-10",XC+10,YB-10,1.7),("mgn YB+10",XC+10,YB+10,1.7)])
