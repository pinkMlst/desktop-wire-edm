import sys
import numpy as np, trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

sys.path.insert(0, "project files")
import r3_lib as L, build_rev3 as B, scene_rev3 as S

sc = S.build("plate")

def shade_collection(tm, color, alpha=1.0):
    tris = tm.vertices[tm.faces]
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    n = np.cross(v1 - v0, v2 - v0)
    ln = np.linalg.norm(n, axis=1, keepdims=True)
    n = n / np.maximum(ln, 1e-9)
    ldir = np.array([0.45, -0.55, 0.70]); ldir /= np.linalg.norm(ldir)
    shade = 0.55 + 0.45 * np.clip(n @ ldir, 0.0, 1.0)
    rgb = np.array(matplotlib.colors.to_rgb(color))
    fc = np.clip(rgb[None, :] * shade[:, None], 0, 1)
    rgba = np.concatenate([fc, np.full((len(fc), 1), alpha)], axis=1)
    return Poly3DCollection(tris, facecolors=rgba, edgecolors="none")

def plot_mesh(ax, man, color, alpha=1.0):
    ax.add_collection3d(shade_collection(L.to_tm(man), color, alpha))

def set_box(ax, x0, x1, y0, y1, z0, z1, elev, azim, title):
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_zlim(z0, z1)
    ax.set_box_aspect([x1-x0, y1-y0, z1-z0])
    ax.view_init(elev=elev, azim=azim)
    ax.set_facecolor("white")
    ax.xaxis.pane.fill = False; ax.yaxis.pane.fill = False; ax.zaxis.pane.fill = False
    ax.grid(True, alpha=0.25)
    ax.set_xlabel("X", fontsize=8); ax.set_ylabel("Y", fontsize=8); ax.set_zlabel("Z", fontsize=8)
    ax.tick_params(labelsize=7)
    ax.set_title(title, fontsize=10, fontweight="bold", pad=6)

fig = plt.figure(figsize=(16, 12), facecolor="white")
fig.suptitle("Rev 3.6h: r3_08d straight plan taper from the nose to the rear flange", fontsize=14, fontweight="bold", y=0.98)

# Top view
axA = fig.add_subplot(221, projection="3d")
plot_mesh(axA, sc["p08d"].man, "#4dabf7")
plot_mesh(axA, sc["p08c"].man, "#69db7c")
plot_mesh(axA, sc["p08"].man, "#ced4da", alpha=0.55)
# overlay intended lines slightly above crown
ys = np.linspace(192.5, 284.0, 40)
xl = 138.0 + (136.0 - 138.0) * (ys - 192.5) / (284.0 - 192.5)
xr = 162.0 + (170.0 - 162.0) * (ys - 192.5) / (284.0 - 192.5)
axA.plot(xl, ys, np.full_like(ys, 230.0), color="black", lw=2.0, label="straight taper")
axA.plot(xr, ys, np.full_like(ys, 230.0), color="black", lw=2.0)
set_box(axA, 118, 182, 175, 310, 180, 232, elev=90, azim=-90, title="A. Top View (+Z): straight taper, no shoulder step, no left jog")
axA.set_zticks([])

# Side view from -X
axB = fig.add_subplot(222, projection="3d")
plot_mesh(axB, sc["p08d"].man, "#4dabf7")
plot_mesh(axB, sc["p08c"].man, "#69db7c")
plot_mesh(axB, sc["p08"].man, "#ced4da", alpha=0.45)
set_box(axB, 120, 180, 170, 305, 175, 232, elev=0, azim=180, title="B. Side View (-X): unstepped top ramp and upward bottom taper")

# 3/4 iso with motor
axC = fig.add_subplot(223, projection="3d")
plot_mesh(axC, sc["p08d"].man, "#4dabf7")
plot_mesh(axC, sc["p08c"].man, "#69db7c")
plot_mesh(axC, sc["p08"].man, "#ced4da", alpha=0.55)
plot_mesh(axC, sc["motor_take"].man, "#495057", alpha=0.9)
plot_mesh(axC, sc["p10"].man, "#ff922b", alpha=0.85)
set_box(axC, 95, 185, 165, 310, 110, 240, elev=24, azim=-140, title="C. 3/4 Iso: r3_08d + r3_08c + r3_08 + take-up motor")

# Top view zoomed plan, orthographic-like, with motor footprint
axD = fig.add_subplot(224, projection="3d")
plot_mesh(axD, sc["p08d"].man, "#4dabf7", alpha=0.95)
plot_mesh(axD, sc["motor_take"].man, "#495057", alpha=0.55)
plot_mesh(axD, sc["p08"].man, "#ced4da", alpha=0.4)
axD.plot(xl, ys, np.full_like(ys, 232.0), color="black", lw=2.2)
axD.plot(xr, ys, np.full_like(ys, 232.0), color="black", lw=2.2)
set_box(axD, 100, 180, 185, 300, 180, 236, elev=90, azim=-90, title="D. Top View: left taper clears take-up motor (min gap 2.22 mm)")
axD.set_zticks([])

plt.tight_layout(rect=[0, 0, 1, 0.96])
out = "project files"
plt.savefig(out, dpi=150, facecolor="white")
print("wrote", out)
