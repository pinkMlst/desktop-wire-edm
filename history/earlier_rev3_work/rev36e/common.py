import trimesh, numpy as np
def eng(path):
    m = trimesh.load(path, process=True)
    v = m.vertices
    e = np.c_[v[:,0] + 126.0, 292.0 - v[:,2], v[:,1]]
    m2 = trimesh.Trimesh(e, m.faces.copy(), process=False)
    if m2.volume < 0: m2.invert()
    return m2
