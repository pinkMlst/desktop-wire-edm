import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import enclosure37_unified as E
from r3_lib import to_tm
import boards as BD

BASE = trimesh.load(E.OUTD + "r3_17a_unified_enclosure_base_x1.stl")
LID = trimesh.load(E.OUTD + "r3_17b_unified_enclosure_lid_x1.stl")
BOARDS = BD.all_boards()

def hexrgb(c):
    c = c.lstrip("#"); return np.array([int(c[i:i+2], 16) for i in (0, 2, 4)]) / 255.0

class Cam:
    def __init__(self, eye_dir, up=(0, 0, 1)):
        f = -np.array(eye_dir, float); f /= np.linalg.norm(f)   # forward
        up = np.array(up, float)
        r = np.cross(f, up); r /= np.linalg.norm(r)
        u = np.cross(r, f)
        self.r, self.u, self.f = r, u, f
    def proj(self, P):
        P = np.asarray(P, float)
        return np.stack([P @ self.r, P @ self.u, P @ self.f], axis=-1)

def render(items, cam, W, H, margin=0.06, bg=(1, 1, 1), edge=0.22, bounds_pts=None):
    """items: list of (mesh, color). orthographic z-buffer."""
    img = np.ones((H, W, 3)) * np.array(bg)
    zb = np.full((H, W), np.inf)
    allp = np.vstack([cam.proj(m.vertices) for m, c in items] + ([cam.proj(bounds_pts)] if bounds_pts is not None else []))
    lo = allp[:, :2].min(0); hi = allp[:, :2].max(0)
    span = hi - lo
    s = min(W * (1 - 2 * margin) / span[0], H * (1 - 2 * margin) / span[1])
    ctr = (lo + hi) / 2
    def to_px(p3):
        q = cam.proj(p3)
        return np.stack([W / 2 + (q[..., 0] - ctr[0]) * s, H / 2 - (q[..., 1] - ctr[1]) * s], axis=-1), q[..., 2]
    light = cam.proj  # unused
    L1 = np.array([0.35, 0.55, 0.75]); L1 /= np.linalg.norm(L1)
    # light in world: from camera side
    Lw = -(cam.f) * 0.8 + cam.u * 0.5 + cam.r * 0.35; Lw /= np.linalg.norm(Lw)
    Lw2 = -(cam.f) * 0.5 - cam.r * 0.6 - cam.u * 0.2; Lw2 /= np.linalg.norm(Lw2)
    for mesh, col in items:
        base_c = hexrgb(col)
        V = mesh.vertices; F = mesh.faces; N = mesh.face_normals
        P = cam.proj(V)
        sx = W / 2 + (P[:, 0] - ctr[0]) * s
        sy = H / 2 - (P[:, 1] - ctr[1]) * s
        sz = P[:, 2]
        # edges: feature edges
        try:
            ang = mesh.face_adjacency_angles
            fe = mesh.face_adjacency_edges[ang > np.radians(25)]
        except Exception:
            fe = np.zeros((0, 2), int)
        bnd = mesh.edges[trimesh.grouping.group_rows(mesh.edges_sorted, require_count=1)]
        edges = np.vstack([fe, bnd]) if len(bnd) else fe
        shade = 0.42 + 0.50 * np.clip(N @ Lw, 0, 1) + 0.16 * np.clip(N @ Lw2, 0, 1)
        for fi, (a, b, c) in enumerate(F):
            xs = np.array([sx[a], sx[b], sx[c]]); ys = np.array([sy[a], sy[b], sy[c]]); zs = np.array([sz[a], sz[b], sz[c]])
            x0 = max(int(np.floor(xs.min())), 0); x1 = min(int(np.ceil(xs.max())) + 1, W)
            y0 = max(int(np.floor(ys.min())), 0); y1 = min(int(np.ceil(ys.max())) + 1, H)
            if x1 <= x0 or y1 <= y0: continue
            area = (xs[1] - xs[0]) * (ys[2] - ys[0]) - (xs[2] - xs[0]) * (ys[1] - ys[0])
            if abs(area) < 1e-9: continue
            gx, gy = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5)
            w0 = ((xs[1] - gx) * (ys[2] - gy) - (xs[2] - gx) * (ys[1] - gy)) / area
            w1 = ((xs[2] - gx) * (ys[0] - gy) - (xs[0] - gx) * (ys[2] - gy)) / area
            w2 = 1 - w0 - w1
            inside = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
            if not inside.any(): continue
            z = w0 * zs[0] + w1 * zs[1] + w2 * zs[2]
            sub = zb[y0:y1, x0:x1]
            m = inside & (z < sub - 1e-4)
            if not m.any(): continue
            sub[m] = z[m]
            img[y0:y1, x0:x1][m] = np.clip(base_c * shade[fi], 0, 1)
        # edge lines, depth tested
        for a, b in edges:
            n = int(max(abs(sx[a] - sx[b]), abs(sy[a] - sy[b])) * 1.5) + 2
            t = np.linspace(0, 1, n)
            px = sx[a] + (sx[b] - sx[a]) * t; py = sy[a] + (sy[b] - sy[a]) * t; pz = sz[a] + (sz[b] - sz[a]) * t
            ix = np.round(px).astype(int); iy = np.round(py).astype(int)
            ok = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < H)
            ix, iy, pz = ix[ok], iy[ok], pz[ok]
            vis = pz <= zb[iy, ix] + 0.35
            ix, iy = ix[vis], iy[vis]
            img[iy, ix] = img[iy, ix] * (1 - edge) + np.array([0.08, 0.08, 0.1]) * edge
    def px_of(p):
        q, _ = to_px(np.array([p], float)); return q[0]
    return img, px_of

def items_base():
    return [(BASE, "#f0a35e")]
def items_lid():
    return [(LID, "#f6c89a")]
def items_boards(keys=("logic", "power", "uno")):
    out = []
    for k in keys:
        for nm, m, c in BOARDS[k]:
            out.append((m, c))
    return out
