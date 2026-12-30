
import sys; sys.path.insert(0,"project files")
import numpy as np, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb
import scene_rev3 as sc, cables_rev3 as cb
from r3_lib import *
S = sc.build("plate")
tris = []   # (depth, polygon xz, color)
def add_mesh(V, F, col, shade=True):
    V = np.asarray(V, float); F = np.asarray(F, int)
    P = V[F]; n = np.cross(P[:,1]-P[:,0], P[:,2]-P[:,0]); ln = np.linalg.norm(n, axis=1); ln[ln==0] = 1; n = n/ln[:,None]
    n[n[:,1] < 0] *= -1
    l = 0.45 + 0.55*np.clip(n @ np.array([0.3, 0.8, 0.5])/np.linalg.norm([0.3,0.8,0.5]), 0, 1)
    c = np.array(to_rgb(col))
    for i in range(len(F)):
        if n[i,1] < -0.0: continue
        tris.append((P[i,:,1].mean(), P[i][:, [0,2]], tuple(np.clip(c*l[i],0,1))))
HIDE = {"p11","p12","p13","p14","psu_body","psu_panel","psu_display","psu_knobs","uno_pcb","tank","tank_rim","tank_cradle"}
for n, it in S.items():
    if n.startswith("_") or n in HIDE: continue
    if it.ui not in ("Internal Electronics",) and n not in ("gus_L","gus_R","p17","p17b","col_L","col_R","beam","shield_term","shield_pcb","psu_post_pos","psu_post_neg"): continue
    me = it.man.to_mesh(); add_mesh(np.asarray(me.vert_properties)[:,:3], np.asarray(me.tri_verts), it.color)
for c in cb.cables():
    pts, _ = cb.centerline(c, XC, YT_NOM); V, F = cb.sweep(pts, cb.env_r(c), 10); add_mesh(V, F, c["cols"][0])
tris.sort(key=lambda t: t[0])
def panel(ax, x0, x1, z0, z1, title):
    ax.add_collection(PolyCollection([t[1] for t in tris], facecolors=[t[2] for t in tris], edgecolors="none", linewidths=0))
    ax.set_xlim(x0, x1); ax.set_ylim(z0, z1); ax.set_aspect("equal"); ax.set_facecolor("#1b1d22"); ax.set_title(title, color="w", fontsize=9)
    ax.tick_params(colors="#aaa", labelsize=6)
fig, axs = plt.subplots(1, 2, figsize=(16, 6.2), facecolor="#1b1d22")
panel(axs[0], 55, 150, 105, 195, "Logic board region, view from the rear (+Y), enclosures hidden")
panel(axs[1], 160, 270, 90, 195, "Power board region, view from the rear (+Y), enclosures hidden")
plt.tight_layout(); plt.savefig("project files", dpi=110, facecolor="#1b1d22")
print("ok", len(tris))
