import sys; sys.path.insert(0,"project files")
exec(open("project files").read().split("g=sect(B.build_05b(),1")[0])
from shapely.geometry import LineString
def rep(label,g,holes):
    out=[]
    geoms=[g] if g.geom_type=="Polygon" else list(g.geoms)
    for name,x,y,r in holes:
        c=Point(x,y); own=c.buffer(r,128).boundary
        best=1e9
        for gg in geoms:
            for ring in [gg.exterior]+list(gg.interiors):
                L=LineString(ring)
                if L.distance(c) < r+0.05 and abs(L.length-2*np.pi*r)<1.0: continue
                best=min(best, L.distance(own))
        out.append((name,round(best,2)))
    print(label,out)
rep("r3_05b wall (X,Z)", sect(B.build_05b(),1,cy-19), [("bore",10,45,4.5),("top",10,53,1.7),("left",2,45,1.7),("right",18,45,1.7)])
rep("r3_05b foot (X,Y)", sect(B.build_05b(),2,40.5), [("mgn X0",0,cy-10,1.7),("mgn X20",20,cy-10,1.7)])
rep("r3_08e wall (Y,Z)", sect(B.build_08e(),0,169), [("bore",YB,173,4.5),("top",YB,181,1.7),("left",YB-8,173,1.7),("right",YB+8,173,1.7)])
rep("r3_08e foot (X,Y)", sect(B.build_08e(),2,168.5), [("mgn YB-10",XC+10,YB-10,1.7),("mgn YB+10",XC+10,YB+10,1.7)])
