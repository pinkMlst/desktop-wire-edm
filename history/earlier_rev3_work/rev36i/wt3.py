
import trimesh
m=trimesh.load('project files', process=True)
print('processed', m.is_watertight, m.body_count, len(m.faces))
m.merge_vertices()
print('merged', m.is_watertight, m.body_count)
trimesh.repair.fill_holes(m)
print('filled', m.is_watertight)
