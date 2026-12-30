
import trimesh
for p in [
 'project files',
 'project files']:
    m=trimesh.load(p)
    print(p.split('/')[-1], 'vol', round(m.volume/1000,3), 'bounds', m.bounds.tolist(), 'wt', m.is_watertight)
