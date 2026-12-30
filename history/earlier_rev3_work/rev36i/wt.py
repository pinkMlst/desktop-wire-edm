
import trimesh, numpy as np
m=trimesh.load('project files')
print('wt', m.is_watertight, 'winding', m.is_winding_consistent, 'euler', m.euler_number, 'bodies', m.body_count)
# edges
from collections import Counter
e=m.edges_sorted
c=Counter(map(tuple, e))
bad=[k for k,v in c.items() if v!=2]
print('bad edges', len(bad))
verts=m.vertices
for a,b in bad[:30]:
    print(np.round(verts[a],3), np.round(verts[b],3), 'count', c[(a,b)])
