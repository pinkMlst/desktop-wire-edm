import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh
from scipy.spatial import cKDTree
import build_rev3 as B
from r3_lib import *
def samp(m): return trimesh.sample.sample_surface(to_tm(m),8000)[0]
def dist(a,b): return max(cKDTree(b).query(a)[0].max(), cKDTree(a).query(b)[0].max())
m=B.build_07()
# mirror about table centre X
bb=np.array(m.bounding_box()).reshape(2,3); cx=bb[:,0].mean()
mir=m.mirror([1,0,0]).translate([2*cx,0,0])
print("table cx",cx,"mirror about own centre vs original",round(dist(samp(m),samp(mir)),2))
print("orig vol",round(m.volume(),1))
diff=m-mir; d2=mir-m
for lab,dd in (("orig-mirror",diff),("mirror-orig",d2)):
    if dd.volume()>0.01:
        for c in dd.decompose(): print(lab,round(c.volume(),1),[round(v,1) for v in c.bounding_box()])
