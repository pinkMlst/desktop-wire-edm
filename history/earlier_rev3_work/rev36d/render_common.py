import numpy as np
from matplotlib.collections import PolyCollection

def basis(elev, azim):
    e = np.radians(elev); a = np.radians(azim)
    # view direction from camera to scene
    d = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    fwd = -d
    up = np.array([0, 0, 1.0])
    if abs(fwd @ up) > 0.999:
        up = np.array([0, 1.0, 0])
    right = np.cross(fwd, up); right /= np.linalg.norm(right)
    up = np.cross(right, fwd); up /= np.linalg.norm(up)
    return right, up, fwd

def draw(ax, meshes, elev, azim, light=(0.4, -0.6, 0.7), edges=False):
    right, up, fwd = basis(elev, azim)
    L = np.array(light, float); L /= np.linalg.norm(L)
    polys = []; cols = []; depth = []
    for tm, color, alpha in meshes:
        tri = tm.triangles
        n = tm.face_normals
        # cull back faces only if closed? keep all, painter sorts
        p = np.stack([tri @ right, tri @ up], axis=-1)
        dep = (tri @ fwd).mean(1)
        shade = 0.55 + 0.45 * np.clip(np.abs(n @ L), 0, 1)
        c = np.array(color)
        cc = np.clip(c[None, :] * shade[:, None], 0, 1)
        polys.append(p); cols.append(np.c_[cc, np.full(len(cc), alpha)]); depth.append(dep)
    P = np.concatenate(polys); C = np.concatenate(cols); D = np.concatenate(depth)
    o = np.argsort(-D)
    pc = PolyCollection(P[o], facecolors=C[o], edgecolors=C[o] if not edges else (0.15, 0.15, 0.15, 0.25), linewidths=0.15 if edges else 0.2, antialiased=True)
    ax.add_collection(pc)
    ax.set_aspect('equal'); ax.autoscale_view()
    ax.axis('off')
    return right, up, fwd

def proj(pt, right, up):
    pt = np.asarray(pt, float)
    return pt @ right, pt @ up
