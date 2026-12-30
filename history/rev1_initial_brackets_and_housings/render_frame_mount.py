import struct
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from matplotlib.patches import Rectangle, Polygon

def load_stl_tris(path):
    with open(path, "rb") as f:
        f.read(80)
        n = struct.unpack("<I", f.read(4))[0]
        dt = np.dtype([("normal", "<f4", 3), ("v", "<f4", (3, 3)), ("attr", "<u2")])
        data = np.frombuffer(f.read(n * 50), dtype=dt)
    tris = data["v"].astype(np.float64)
    e1 = tris[:, 1] - tris[:, 0]
    e2 = tris[:, 2] - tris[:, 0]
    nrm = np.cross(e1, e2)
    lens = np.linalg.norm(nrm, axis=1, keepdims=True)
    nrm = np.divide(nrm, np.where(lens > 1e-12, lens, 1.0))
    return tris, nrm

def tris_bounds(tris):
    pts = tris.reshape(-1, 3)
    return pts.min(axis=0), pts.max(axis=0)

def rot_z(tris, nrm, deg):
    th = np.radians(deg)
    c, s = np.cos(th), np.sin(th)
    R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    return tris @ R.T, nrm @ R.T

pwr_tris, pwr_nrm = load_stl_tris("project files")
log_tris, log_nrm = load_stl_tris("project files")

def add_box(ax, x0, y0, z0, dx, dy, dz, color, alpha=0.85, edgecolor="#222222", lw=0.6):
    verts = np.array([
        [x0,    y0,    z0],
        [x0+dx, y0,    z0],
        [x0+dx, y0+dy, z0],
        [x0,    y0+dy, z0],
        [x0,    y0,    z0+dz],
        [x0+dx, y0,    z0+dz],
        [x0+dx, y0+dy, z0+dz],
        [x0,    y0+dy, z0+dz],
    ])
    faces = [
        [verts[0], verts[1], verts[2], verts[3]],
        [verts[4], verts[5], verts[6], verts[7]],
        [verts[0], verts[1], verts[5], verts[4]],
        [verts[2], verts[3], verts[7], verts[6]],
        [verts[1], verts[2], verts[6], verts[5]],
        [verts[4], verts[7], verts[3], verts[0]],
    ]
    poly = Poly3DCollection(faces, facecolors=color, edgecolors=edgecolor, linewidths=lw, alpha=alpha)
    ax.add_collection3d(poly)

def add_mesh(ax, tris, nrm, offset, color="#c86b28", alpha=0.96):
    t = tris + np.asarray(offset)[None, None, :]
    light = np.array([-0.4, 0.55, 0.72])
    light = light / np.linalg.norm(light)
    shade = 0.50 + 0.50 * np.clip(nrm @ light, -0.25, 1.0)
    base_rgb = np.array(matplotlib.colors.to_rgb(color))
    fcolors = np.clip(base_rgb[None, :] * shade[:, None], 0, 1)
    rgba = np.column_stack([fcolors, np.full(len(fcolors), alpha)])
    poly = Poly3DCollection(t, facecolors=rgba, edgecolors="none")
    ax.add_collection3d(poly)
    return tris_bounds(t)

fig = plt.figure(figsize=(16.0, 7.8), dpi=180, facecolor="white")
gs = fig.add_gridspec(1, 2, width_ratios=[1.32, 1.0], left=0.03, right=0.97, top=0.88, bottom=0.08, wspace=0.14)

# ================= LEFT PANEL: 3D VIEW FROM DRY REAR SIDE =================
ax = fig.add_subplot(gs[0, 0], projection="3d")
ax.set_facecolor("white")

extrusion_col = "#b8c0c8"
dry_rail_col  = "#8fa6bf"

# 300 x 300 mm 2020 base frame (Z = 0..20 mm)
add_box(ax, 0,   0,   0, 20,  300, 20, extrusion_col, alpha=0.9)   # Left
add_box(ax, 280, 0,   0, 20,  300, 20, extrusion_col, alpha=0.9)   # Right
add_box(ax, 20,  0,   0, 260, 20,  20, extrusion_col, alpha=0.9)   # Front
add_box(ax, 20,  280, 0, 260, 20,  20, dry_rail_col,  alpha=0.95)  # Rear dry rail

# Acrylic dielectric tank (~252 x 200 x 103 mm) inside the 260x260 opening
add_box(ax, 24, 25, 0, 252, 200, 103, "#8bd3f5", alpha=0.18, edgecolor="#1c7ed6", lw=0.9)

# Power box: ears on -Y -> align to Y=280 (inner edge of rear rail), Z=20 (top of rail)
pb_min, pb_max = tris_bounds(pwr_tris)
pwr_off = [32.0 - pb_min[0], 280.0 - pb_min[1], 20.0 - pb_min[2]]
b_pwr = add_mesh(ax, pwr_tris, pwr_nrm, pwr_off, color="#c86b28", alpha=0.96)

# Logic box: rotated 180 deg so ears sit on rear rail, 5-wire comb faces outward (+Y), USB faces right (+X)
log_r_tris, log_r_nrm = rot_z(log_tris, log_nrm, 180.0)
lb_min, lb_max = tris_bounds(log_r_tris)
log_off = [175.0 - lb_min[0], 280.0 - lb_min[1], 20.0 - lb_min[2]]
b_log = add_mesh(ax, log_r_tris, log_r_nrm, log_off, color="#2b6cb0", alpha=0.96)

# Red M3 bolt markers along the top T-slot of the rear rail
pwr_mid_x = 0.5 * (b_pwr[0][0] + b_pwr[1][0]) + 5.0
log_mid_x = 0.5 * (b_log[0][0] + b_log[1][0])
for bx in [pwr_mid_x - 20, pwr_mid_x + 20, log_mid_x - 20, log_mid_x + 20]:
    ax.scatter([bx], [290], [27], color="#e03131", s=38, depthshade=False, zorder=10)

# Clean, well-separated 2D overlay callouts on the 3D axes (no 3D overlap!)
ax.text2D(0.03, 0.90,
          "LOGIC BOARD BOX (13/14)\n"
          "- Rotated 180 deg on rear rail\n"
          "- 5-wire comb faces outward (+Y)\n"
          "- Pico USB faces open right (+X)",
          transform=ax.transAxes, fontsize=8.3, fontweight="bold", color="#1a365d",
          bbox=dict(boxstyle="round,pad=0.35", fc="#e7f5ff", ec="#2b6cb0", lw=1.0))

ax.text2D(0.55, 0.90,
          "POWER BOARD BOX (11/12)\n"
          "- Bolted to rear 2020 rail\n"
          "- 4-wire comb faces left (-X)\n"
          "- Cooling vents face right (+X)",
          transform=ax.transAxes, fontsize=8.3, fontweight="bold", color="#9c4221",
          bbox=dict(boxstyle="round,pad=0.35", fc="#fff4e6", ec="#c86b28", lw=1.0))

ax.text2D(0.03, 0.04,
          "Both boxes bolt to the top T-slot of the DRY REAR 2020 RAIL\n"
          "using 4x M3 sliding T-nuts (red dots), keeping all electronics outside the wet tank zone.",
          transform=ax.transAxes, fontsize=8.2, fontweight="bold", color="#1f2937",
          bbox=dict(boxstyle="round,pad=0.35", fc="#f8f9fa", ec="#adb5bd", lw=0.9))

ax.text(150, 115, 110, "Acrylic Dielectric Tank\n(wet zone inside frame)",
        color="#1864ab", fontsize=8.5, fontweight="bold", ha="center")

ax.set_xlim(-10, 320)
ax.set_ylim(-10, 405)
ax.set_zlim(-10, 145)
ax.set_box_aspect([330, 415, 155])
# View from rear-right looking toward the enclosures on the dry rear rail!
ax.view_init(elev=30, azim=62)
ax.set_xlabel("X (mm)", fontsize=8, labelpad=2)
ax.set_ylabel("Y (mm)", fontsize=8, labelpad=2)
ax.set_zlabel("Z (mm)", fontsize=8, labelpad=2)
ax.tick_params(labelsize=7)
ax.set_title("1. Where They Mount: Outside the Dry Rear 2020 Rail", fontsize=11.5, fontweight="bold", pad=8)

# ================= RIGHT PANEL: ZOOMED SIDE CROSS-SECTION =================
ax2 = fig.add_subplot(gs[0, 1])
ax2.set_facecolor("white")
ax2.set_aspect("equal")

ax2.axhline(0, color="#868e96", lw=1.2, ls="--")
ax2.text(-22, -5.8, "Table / bench surface (Z = 0)", fontsize=8.0, color="#495057")

# 2020 extrusion cross-section (Y=0..20, Z=0..20)
ax2.add_patch(Rectangle((0, 0), 20, 20, fc="#adb5bd", ec="#343a40", lw=1.5))
ax2.add_patch(Rectangle((7, 14.5), 6, 5.5, fc="white", ec="#343a40", lw=0.8))
ax2.add_patch(Rectangle((7, 0),    6, 5.5, fc="white", ec="#343a40", lw=0.8))
ax2.add_patch(Rectangle((0, 7),    5.5, 6, fc="white", ec="#343a40", lw=0.8))
ax2.add_patch(Rectangle((14.5, 7), 5.5, 6, fc="white", ec="#343a40", lw=0.8))
ax2.text(10, 10, "2020\nRail", fontsize=7.5, fontweight="bold", ha="center", va="center", color="#212529")

# M3 sliding T-nut + M3x10 bolt
ax2.add_patch(Rectangle((6, 15.2), 8, 3.2, fc="#495057", ec="#212529", lw=1.0))
ax2.add_patch(Rectangle((8.5, 16.0), 3.0, 11.5, fc="#e03131", ec="#7f1d1d", lw=0.9))
ax2.add_patch(Rectangle((7.2, 25.0), 5.6, 2.8,  fc="#e03131", ec="#7f1d1d", lw=0.9))

# 5 mm ear sitting flush on top of 2020 rail (Z=20..25)
ax2.add_patch(Rectangle((1, 20), 19, 5, fc="#d97706", ec="#78350f", lw=1.3, alpha=0.92))

# Enclosure body hanging outside rail, elevated 20 mm above bench (Z=20..64.4)
ax2.add_patch(Rectangle((20, 20), 66, 44.4, fc="#fed7aa", ec="#9a3412", lw=1.5, alpha=0.85))
ax2.add_patch(Rectangle((22.8, 22.4), 60.4, 42.0, fc="#fff7ed", ec="#c2410c", lw=0.8, ls=":"))
# Lid with drip skirt
ax2.add_patch(Rectangle((18.5, 61.5), 69, 6.0, fc="#f59e0b", ec="#78350f", lw=1.3, alpha=0.92))

# 5x7 perfboard on 8 mm standoffs
ax2.add_patch(Rectangle((26, 22.4), 4, 8, fc="#d97706", ec="#78350f", lw=0.8))
ax2.add_patch(Rectangle((76, 22.4), 4, 8, fc="#d97706", ec="#78350f", lw=0.8))
ax2.add_patch(Rectangle((25, 30.4), 56, 1.8, fc="#2f9e44", ec="#1b5e20", lw=1.0))
ax2.text(44, 38.0, "5x7 cm Perfboard\n(8 mm standoffs)", fontsize=7.5, ha="center", color="#1b5e20", fontweight="bold")

# MOSFET + heatsink headroom
ax2.add_patch(Rectangle((63, 32.2), 16, 25, fc="#868e96", ec="#343a40", lw=0.9, alpha=0.85))
ax2.text(71, 44.5, "Caps /\nHeatsink\n(42 mm\nroom)", fontsize=6.8, ha="center", va="center", color="white", fontweight="bold")

# Downward angled wire exit comb + zip-tie strain relief
comb_poly = Polygon([[86, 20], [98, 20], [98, 34], [86, 40]], fc="#fb923c", ec="#9a3412", lw=1.2, alpha=0.92)
ax2.add_patch(comb_poly)
ax2.plot([80, 91, 93, 93, 88], [32, 23, 18, 8, 4], color="#111827", lw=2.4)
ax2.add_patch(Rectangle((91.2, 21.5), 3.6, 2.2, fc="#1f2937", ec="black", lw=0.7))

# Clean, zero-overlap callouts
ax2.annotate("M3 x 10 bolt + M3 sliding T-nut\n(2 ears per box, 40 mm pitch)",
             xy=(10, 27.8), xytext=(-22, 52),
             arrowprops=dict(arrowstyle="->", color="#e03131", lw=1.3),
             fontsize=8.0, fontweight="bold", color="#b91c1c",
             bbox=dict(boxstyle="round,pad=0.28", fc="#fff5f5", ec="#e03131", lw=0.8))

ax2.annotate("5 mm ear sits flush\non top of 2020 rail",
             xy=(12, 22.5), xytext=(-22, 34),
             arrowprops=dict(arrowstyle="->", color="#9a3412", lw=1.1),
             fontsize=7.6, color="#7c2d12")

ax2.annotate("Drip-skirt lid sheds\nsplashes outside walls",
             xy=(53, 67.5), xytext=(28, 76),
             arrowprops=dict(arrowstyle="->", color="#92400e", lw=1.1),
             fontsize=8.1, fontweight="bold", color="#92400e")

ax2.annotate("Angled wire exit +\nzip-tie strain relief",
             xy=(94, 34), xytext=(89, 54),
             arrowprops=dict(arrowstyle="->", color="#111827", lw=1.2),
             fontsize=7.8, fontweight="bold", color="#111827", ha="center",
             bbox=dict(boxstyle="round,pad=0.25", fc="#f8f9fa", ec="#495057", lw=0.8))

ax2.annotate("", xy=(28, 0), xytext=(28, 20),
             arrowprops=dict(arrowstyle="<->", color="#1c7ed6", lw=1.3))
ax2.text(31, 10, "20 mm clearance\nunder box for wires", fontsize=7.8, color="#1864ab", va="center", fontweight="bold")

ax2.annotate("Wet zone\n(tank side)", xy=(-2, 10), xytext=(-15, 10),
             arrowprops=dict(arrowstyle="<-", color="#1c7ed6", lw=1.2),
             fontsize=7.6, color="#1864ab", ha="center", va="center")

ax2.set_xlim(-24, 114)
ax2.set_ylim(-10, 86)
ax2.set_xlabel("Outside of Frame (+Y, mm)", fontsize=8.5)
ax2.set_ylabel("Height Above Bench (Z, mm)", fontsize=8.5)
ax2.tick_params(labelsize=8)
ax2.grid(True, linestyle=":", alpha=0.35)
ax2.set_title("2. How They Bolt On: Side Cross-Section", fontsize=11.5, fontweight="bold", pad=8)

fig.suptitle("Wire EDM Electronics Enclosures: 2020 Frame Mounting Guide", fontsize=14, fontweight="bold", y=0.96)
out = "project files"
plt.savefig(out, dpi=180, facecolor="white")
print("Saved:", out)
