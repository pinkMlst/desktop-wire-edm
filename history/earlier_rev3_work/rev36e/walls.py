import sys; sys.path.insert(0, 'project files')
import numpy as np, trimesh
from scipy.spatial import cKDTree

def dense_surface(mesh, pitch=0.2):
    pts, fid = trimesh.sample.sample_surface(mesh, int(mesh.area / pitch**2) * 2, seed=1)
    return np.vstack([pts, mesh.vertices])

def slot_points(ref):
    V = ref.vertices
    groups = {}
    rs = V[(V[:,1] > 286.15) & (V[:,1] < 289.05)]
    for name, z0, z1 in (('rear_top', 215.1, 220.9), ('rear_mid', 203.1, 208.9), ('rear_low', 191.1, 196.9)):
        s = rs[(rs[:,2] > z0-0.05) & (rs[:,2] < z1+0.05)]
        # exclude outer mouth rim? keep all
        groups[name+'_L'] = s[s[:,0] < 150]
        groups[name+'_R'] = s[s[:,0] > 150]
    ns = V[(V[:,2] > 191.95) & (V[:,2] < 199.05) & (V[:,1] > 190) & (V[:,1] < 207)]
    for y, nm in ((194.0, 'nose_front'), (203.0, 'nose_rear')):
        s = ns[np.abs(ns[:,1]-y) < 3.0]
        groups[nm+'_L'] = s[s[:,0] < 150]
        groups[nm+'_R'] = s[s[:,0] > 150]
    return groups

def densify_edges(pts, step=0.15):
    # pts are vertices; add nothing, rely on dense surface sampling of target. Also subdivide by returning pts
    return pts

def walls(target, ref, pitch=0.15):
    S = dense_surface(target, pitch)
    tree = cKDTree(S)
    out = {}
    for k, P in slot_points(ref).items():
        if len(P) == 0:
            out[k] = None; continue
        d, idx = tree.query(P)
        # distance from slot boundary vertex to nearest surface point of target.
        # If the slot boundary is still a boundary of target, nearest is itself ~0 if sampled... 
        # So exclude surface points that belong to the slot itself: nearest point that is NOT within the slot cavity?
        out[k] = (float(d.min()), P[d.argmin()].round(2).tolist())
    return out

if __name__ == '__main__':
    ref = trimesh.load('project files')
    print('ref bounds', ref.bounds.round(2).tolist())
    g = slot_points(ref)
    for k, v in g.items(): print(k, len(v))
