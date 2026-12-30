import sys, math
import numpy as np, trimesh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

sys.path.insert(0, "project files")
import r3_lib as L, build_rev3 as B, scene_rev3 as S

sc = S.build(variant="plate")

def plot_mesh(ax, man, color, alpha=1.0, edge=None, lw=0.1, simp=None):
    tm = L.to_tm(man)
    if simp and len(tm.faces) > simp:
        try:
            tm = tm.simplify_quadric_decimation(face_count=simp)
        except Exception:
            pass
    tris = tm.vertices[tm.faces]
    # Simple directional shading for crisp white-bg renders
    v0, v1, v2 = tris[:, 0], tris[:, 1], tris[:, 2]
    n = np.cross(v1 - v0, v2 - v0)
    ln = np.linalg.norm(n, axis=1, keepdims=True)
    n = n / np.maximum(ln, 1e-9)
    ldir = np.array([0.45, -0.55, 0.70]); ldir /= np.linalg.norm(ldir)
    shade = 0.50 + 0.50 * np.clip(n @ ldir, 0.0, 1.0)
    rgb = np.array(matplotlib.colors.to_rgb(color))
    fc = np.clip(rgb[None, :] * shade[:, None], 0, 1)
    rgba = np.concatenate([fc, np.full((len(fc), 1), alpha)], axis=1)
    coll = Poly3DCollection(tris, facecolors=rgba, edgecolors=edge if edge else "none", linewidths=lw)
    ax.add_collection3d(coll)

def set_box(ax, x0, x1, y0, y1, z0, z1, elev, azim, title):
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_zlim(z0, z1)
    ax.set_box_aspect([x1 - x0, y1 - y0, z1 - z0])
    ax.view_init(elev=elev, azim=azim)
    ax.set_facecolor("white")
    ax.xaxis.pane.fill = False; ax.yaxis.pane.fill = False; ax.zaxis.pane.fill = False
    ax.grid(True, alpha=0.2)
    ax.set_xlabel("X", fontsize=8); ax.set_ylabel("Y", fontsize=8); ax.set_zlabel("Z", fontsize=8)
    ax.tick_params(labelsize=7)
    ax.set_title(title, fontsize=10, fontweight="bold", pad=4)

# ==================== FIGURE 1: r3_08d + r3_08c ====================
fig = plt.figure(figsize=(15, 11), facecolor="white")
fig.suptitle("Rev 3.6g: r3_08d Upper Arm & r3_08c Nozzle/Pulley Holder", fontsize=14, fontweight="bold", y=0.98)

# A: 3/4 Iso
axA = fig.add_subplot(221, projection="3d")
plot_mesh(axA, sc["p08d"].man, "#4dabf7", alpha=1.0, simp=6000)
plot_mesh(axA, sc["p08c"].man, "#69db7c", alpha=1.0)
plot_mesh(axA, sc["nozzle_power"].man, "#e6b800", alpha=1.0)
plot_mesh(axA, sc["ring_terminal"].man, "#212529", alpha=1.0)
plot_mesh(axA, sc["washer_m6"].man, "#adb5bd", alpha=1.0)
plot_mesh(axA, sc["nut_m6"].man, "#868e96", alpha=1.0)
plot_mesh(axA, sc["pul_F3"].man, "#dee2e6", alpha=1.0)
set_box(axA, 120, 180, 160, 295, 92, 232, elev=22, azim=-132, title="A. 3/4 Iso: 3-Sided Nose Arch, Matched 08c Top, Rounded Fork")

# B: Side view (Y-Z)
axB = fig.add_subplot(222, projection="3d")
plot_mesh(axB, sc["p08d"].man, "#4dabf7", alpha=1.0, simp=6000)
plot_mesh(axB, sc["p08c"].man, "#69db7c", alpha=1.0)
plot_mesh(axB, sc["p08"].man, "#ced4da", alpha=0.45)
plot_mesh(axB, sc["nozzle_power"].man, "#e6b800", alpha=1.0)
plot_mesh(axB, sc["pul_F3"].man, "#adb5bd", alpha=1.0)
# Show 4 x M3x14 rear bolts + 4 x M3x14 nose bolts in red
for dx, zz in B.HANGER_ROWS:
    for sgn in (-1, 1):
        plot_mesh(axB, L.cyl_y(3.0, 286, 300, L.XC + sgn*dx, zz, 16) + L.cyl_y(5.5, 300, 303, L.XC + sgn*dx, zz, 16), "#fa5252")
for yy in B.NH_Y_36:
    for sgn in (-1, 1):
        plot_mesh(axB, L.cyl_z(3.0, 180, 194, L.XC + sgn*7, yy, 16) + L.cyl_z(5.5, 177, 180, L.XC + sgn*7, yy, 16), "#fa5252")
set_box(axB, 120, 180, 160, 310, 92, 232, elev=0, azim=-180, title="B. Side View (-X): Unstepped Top Ramp & Tapered Bottom (No Wire-Tunnel Bolt)")

# C: 2D cross-section overlay proving identical profile on all 3 sides of nose + smooth Y-Z side envelope
axC = fig.add_subplot(223)
tm08d = L.to_tm(sc["p08d"].man)
for y_s, col, lab in [(192.5, "#ff922b", "Y=192.5 (dome/body seam)"), (200.0, "#1c7ed6", "Y=200.0 (nose slot zone)")]:
    sec = tm08d.section(plane_origin=[L.XC, y_s, 195], plane_normal=[0, 1, 0])
    if sec is not None:
        for ent in sec.entities:
            pts = sec.vertices[ent.points]
            axC.plot(pts[:, 0] - L.XC, pts[:, 2], color=col, lw=2.2, label=lab)
            lab = None
# Front meridian X=XC for Y <= 192.5 mapped to r = -(Y - 192.5)
sec_f = tm08d.section(plane_origin=[L.XC, 190, 195], plane_normal=[1, 0, 0])
if sec_f is not None:
    lab = "Front -Y meridian (r = 192.5 - Y)"
    for ent in sec_f.entities:
        pts = sec_f.vertices[ent.points]
        mask = pts[:, 1] <= 192.6
        if mask.sum() > 2:
            p2 = pts[mask]
            axC.plot(192.5 - p2[:, 1], p2[:, 2], "--", color="#e03131", lw=2.0, label=lab)
            lab = None
axC.set_aspect("equal"); axC.grid(True, alpha=0.3)
axC.set_xlabel("Radial offset from nose centre (mm)"); axC.set_ylabel("Z (mm)")
axC.set_title("C. Seamless 3-Sided Nose Profile Verification", fontsize=10, fontweight="bold")
axC.legend(fontsize=8, loc="lower center")

# D: Close-up of press-fit MK8 nozzle boss + exposed M6 thread
axD = fig.add_subplot(224, projection="3d")
# Cut r3_08c at X=XC to show internal press-fit hex pocket + seat ring
p08c_cut = sc["p08c"].man ^ L.box(L.XC, 200, 155, 195, 92, 118)
plot_mesh(axD, p08c_cut, "#69db7c", alpha=0.95)
plot_mesh(axD, sc["nozzle_power"].man, "#e6b800", alpha=1.0)
plot_mesh(axD, sc["ring_terminal"].man, "#212529", alpha=1.0)
plot_mesh(axD, sc["washer_m6"].man, "#adb5bd", alpha=1.0)
plot_mesh(axD, sc["nut_m6"].man, "#868e96", alpha=1.0)
set_box(axD, 140, 166, 160, 186, 93, 113, elev=16, azim=-145, title="D. Press-Fit MK8 Boss (5.5 mm, 6.18 AF) + Full 5.0 mm Exposed M6 Thread")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("project files", dpi=150, facecolor="white")
plt.close(fig)

# ==================== FIGURE 2: r3_10 + r3_08 + r3_09 ====================
fig2 = plt.figure(figsize=(15, 11), facecolor="white")
fig2.suptitle("Rev 3.6g: Lowered r3_10 Motor Mount (-14 mm, TK_Z=136) & 3rd M3 Screw on r3_08", fontsize=14, fontweight="bold", y=0.98)

m3_bolts = None
for xx, zz in B.TK_BOLTS_36G:
    b_ = L.cyl_y(3.0, 287, 299, xx, zz, 16) + L.cyl_y(5.5, 284, 287, xx, zz, 16)
    m3_bolts = b_ if m3_bolts is None else m3_bolts + b_
m4_bolts = None
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        b_ = L.cyl_x(4.0, 132, 139.6, L.TK_Y + dy, L.TK_Z + dz, 16) + L.cyl_x(7.6, 137.2, 139.6, L.TK_Y + dy, L.TK_Z + dz, 16)
        m4_bolts = b_ if m4_bolts is None else m4_bolts + b_

# A: 3/4 Iso
ax1 = fig2.add_subplot(221, projection="3d")
plot_mesh(ax1, sc["p10"].man, "#ff922b", alpha=1.0)
plot_mesh(ax1, sc["p08"].man, "#74c0fc", alpha=0.85)
plot_mesh(ax1, sc["p09"].man, "#69db7c", alpha=0.85)
plot_mesh(ax1, sc["motor_take"].man, "#495057", alpha=0.85)
plot_mesh(ax1, sc["spool_take"].man, "#339af0", alpha=0.75)
plot_mesh(ax1, m3_bolts, "#e03131", alpha=1.0)
plot_mesh(ax1, m4_bolts, "#fcc419", alpha=1.0)
set_box(ax1, 95, 180, 240, 315, 105, 238, elev=20, azim=-55, title="A. 3/4 Iso: Lowered r3_10 + 3 x M3x12 (Red) + 4 x M4 (Yellow)")

# B: Side view (+X looking -X)
ax2 = fig2.add_subplot(222, projection="3d")
plot_mesh(ax2, sc["p10"].man, "#ff922b", alpha=0.95)
plot_mesh(ax2, sc["p08"].man, "#74c0fc", alpha=0.40)
plot_mesh(ax2, sc["p09"].man, "#69db7c", alpha=0.75)
plot_mesh(ax2, sc["motor_take"].man, "#495057", alpha=0.70)
plot_mesh(ax2, m3_bolts, "#e03131", alpha=1.0)
plot_mesh(ax2, m4_bolts, "#fcc419", alpha=1.0)
set_box(ax2, 95, 180, 240, 310, 105, 225, elev=0, azim=0, title="B. Right Side (+X): All 4 M4 Clear (Bottom-Rear M4 Z=125 Clears r3_09 Scallop)")

# C: Rear view (+Y looking -Y, r3_08 translucent)
ax3 = fig2.add_subplot(223, projection="3d")
plot_mesh(ax3, sc["p10"].man, "#ff922b", alpha=1.0)
plot_mesh(ax3, sc["p08"].man, "#74c0fc", alpha=0.25)
plot_mesh(ax3, sc["p09"].man, "#69db7c", alpha=0.60)
plot_mesh(ax3, sc["motor_take"].man, "#495057", alpha=0.80)
plot_mesh(ax3, m3_bolts, "#e03131", alpha=1.0)
plot_mesh(ax3, m4_bolts, "#fcc419", alpha=1.0)
set_box(ax3, 100, 180, 245, 305, 105, 210, elev=0, azim=90, title="C. From Behind (+Y, r3_08 Translucent): 3rd M3 Added at (133, 182)")

# D: Front view (-Y looking +Y)
ax4 = fig2.add_subplot(224, projection="3d")
plot_mesh(ax4, sc["p10"].man, "#ff922b", alpha=1.0)
plot_mesh(ax4, sc["p08"].man, "#74c0fc", alpha=0.80)
plot_mesh(ax4, sc["p09"].man, "#69db7c", alpha=0.80)
plot_mesh(ax4, sc["motor_take"].man, "#495057", alpha=0.45)
plot_mesh(ax4, m3_bolts, "#e03131", alpha=1.0)
plot_mesh(ax4, m4_bolts, "#fcc419", alpha=1.0)
set_box(ax4, 100, 180, 245, 305, 105, 210, elev=0, azim=-90, title="D. Front (-Y): Wide 34 x 38 mm 3-Bolt Triangle, Zero Head Interference")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("project files", dpi=150, facecolor="white")
plt.close(fig2)
print("Rendered both preview PNGs successfully.")
