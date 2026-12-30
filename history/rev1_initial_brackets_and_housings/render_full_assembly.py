import struct
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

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

def add_box(ax, x0, y0, z0, dx, dy, dz, color, alpha=0.88, edgecolor="#222222", lw=0.6):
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

def add_mesh(ax, tris, nrm, offset, color="#c86b28", alpha=0.95):
    t = tris + np.asarray(offset)[None, None, :]
    light = np.array([0.45, -0.5, 0.74])
    light = light / np.linalg.norm(light)
    shade = 0.50 + 0.50 * np.clip(nrm @ light, -0.25, 1.0)
    base_rgb = np.array(matplotlib.colors.to_rgb(color))
    fcolors = np.clip(base_rgb[None, :] * shade[:, None], 0, 1)
    rgba = np.column_stack([fcolors, np.full(len(fcolors), alpha)])
    poly = Poly3DCollection(t, facecolors=rgba, edgecolors="none")
    ax.add_collection3d(poly)
    return tris_bounds(t)

pwr_tris, pwr_nrm = load_stl_tris("project files")
log_tris, log_nrm = load_stl_tris("project files")

fig = plt.figure(figsize=(15.5, 8.2), dpi=180, facecolor="white")
gs = fig.add_gridspec(1, 2, width_ratios=[1.25, 1.0], left=0.02, right=0.98, top=0.90, bottom=0.06, wspace=0.06)

def draw_machine(ax, elev, azim, title, show_callouts="front"):
    ax.set_facecolor("white")
    extr = "#b8c0c8"
    rear = "#8fa6bf"
    rail = "#495057"
    carr = "#2f9e44"
    abs_p = "#e8590c"
    motor = "#212529"

    # 1. Base 300x300 mm 2020 frame (4 bars, Z=0..20)
    add_box(ax, 0,   0,   0, 20,  300, 20, extr, alpha=0.92)  # Left rail (Y-axis sits here)
    add_box(ax, 280, 0,   0, 20,  300, 20, extr, alpha=0.92)  # Right rail
    add_box(ax, 20,  0,   0, 260, 20,  20, extr, alpha=0.92)  # Front rail
    add_box(ax, 20,  280, 0, 260, 20,  20, rear, alpha=0.95)  # Rear DRY rail

    # 2. Acrylic Dielectric Tank inside base (X=24..276, Y=25..225, Z=0..103)
    add_box(ax, 24, 25, 0, 252, 200, 103, "#74c0fc", alpha=0.18, edgecolor="#1c7ed6", lw=0.9)

    # 3. Stationary Rear Wire Column (vertical 2020 bar at X=140..160, Y=280..300, Z=20..300)
    # + Top Horizontal Overhang Arm (2020 bar at X=140..160, Y=165..300, Z=280..300)
    # + Lower Submerged Wire Arm reaching under the workpiece inside the tank
    add_box(ax, 140, 280, 20,  20, 20,  280, rear, alpha=0.95)   # Vertical wire column
    add_box(ax, 140, 175, 280, 20, 105, 20,  rear, alpha=0.95)   # Upper wire C-arm
    # Upper MK8 nozzle guide block (08) at X=150, Y=180, Z=130..280 (drop mast / guide)
    add_box(ax, 144, 175, 130, 12, 16,  150, abs_p, alpha=0.90)  # Upper guide mast + MK8 nozzle holder
    # Lower ceramic 608-2RS bearing guide (09) arm reaching from rear column down into tank (Z=20..40)
    add_box(ax, 144, 175, 20,  12, 105, 14,  abs_p, alpha=0.90)  # Lower C-arm to ceramic bearing
    # Vertical Brass/Copper Cutting Wire (X=150, Y=180, Z=25..295)
    ax.plot([150, 150], [180, 180], [27, 290], color="#f59f00", lw=2.8, zorder=12)
    # Worm gear take-up motor + spool at top of rear column
    add_box(ax, 128, 255, 300, 44, 34, 28, motor, alpha=0.90)

    # 4. Y-Axis along LEFT 2020 rail (X=0..20): MGN12H rail + carriage + NEMA 17 + Tr8x2 leadscrew
    add_box(ax, 4,   25,  20, 12, 250, 8,  rail, alpha=0.95)     # MGN12H Y-rail
    add_box(ax, 0,   0,   20, 42, 42,  42, motor, alpha=0.90)    # Y NEMA 17 motor (front-left)
    ax.plot([28, 28], [42, 285], [45, 45], color="#868e96", lw=2.5)  # Y Tr8x2 leadscrew
    add_box(ax, 0,   125, 28, 27, 45,  10, carr, alpha=0.95)     # MGN12H Y-carriage
    # 95 mm Y-to-X Gantry Riser (06) on Y-carriage (Z=38..128)
    add_box(ax, 0,   135, 38, 24, 30,  90, abs_p, alpha=0.92)

    # 5. X-Axis Gantry Beam (2020 bar spanning X=0..300 at Y=140..160, Z=128..148 -> clears 103 mm tank!)
    add_box(ax, 0,   140, 128, 300, 20, 20, extr, alpha=0.92)
    # X-axis MGN12H rail on front face/top of X-beam + X NEMA 17 + X leadscrew
    add_box(ax, 25,  144, 148, 250, 12, 8,  rail, alpha=0.95)
    add_box(ax, 275, 132, 148, 42,  42, 42, motor, alpha=0.90)   # X NEMA 17 motor (right end)
    ax.plot([25, 275], [150, 150], [168, 168], color="#868e96", lw=2.5)  # X Tr8x2 leadscrew
    # X-carriage + Workpiece Arm Clamp (07) dipping down into the dielectric tank!
    add_box(ax, 128, 136, 156, 45,  27, 10, carr, alpha=0.95)
    add_box(ax, 143, 138, 65,  14,  14, 91, abs_p, alpha=0.92)   # Vertical workpiece dipper arm
    # Steel gear blank workpiece submerged in tank right at the cutting wire!
    add_box(ax, 130, 152, 65,  40,  34, 8,  "#495057", alpha=0.95, edgecolor="black", lw=1.0)

    # 6. Power Board Box (11) & Logic Board Box (13) bolted to DRY REAR 2020 RAIL (flanking the rear column!)
    # Power box on LEFT half of rear rail (X=25..125, right next to the vertical wire column at X=140!)
    pb_min, pb_max = tris_bounds(pwr_tris)
    add_mesh(ax, pwr_tris, pwr_nrm, [28.0 - pb_min[0], 280.0 - pb_min[1], 20.0 - pb_min[2]], color="#c86b28", alpha=0.95)

    # Logic box on RIGHT half of rear rail (X=175..265, rotated 180 deg)
    log_r_tris, log_r_nrm = rot_z(log_tris, log_nrm, 180.0)
    lb_min, lb_max = tris_bounds(log_r_tris)
    add_mesh(ax, log_r_tris, log_r_nrm, [175.0 - lb_min[0], 280.0 - lb_min[1], 20.0 - lb_min[2]], color="#2b6cb0", alpha=0.95)

    # 7. SHORT TWISTED-PAIR SPARK FEED (~20 cm) from Power Board straight up the rear wire column to MK8 nozzle!
    sx = [75, 115, 140, 146, 150]
    sy = [310, 305, 290, 220, 182]
    sz = [42,  65,  140, 140, 135]
    ax.plot(sx, sy, sz, color="#e03131", lw=3.0, ls="-", zorder=15)

    ax.set_xlim(-15, 325)
    ax.set_ylim(-10, 395)
    ax.set_zlim(0, 335)
    ax.set_box_aspect([340, 405, 335])
    ax.view_init(elev=elev, azim=azim)
    ax.set_xlabel("X (mm)", fontsize=8, labelpad=1)
    ax.set_ylabel("Y (mm)", fontsize=8, labelpad=1)
    ax.set_zlabel("Z (mm)", fontsize=8, labelpad=1)
    ax.tick_params(labelsize=7)
    ax.set_title(title, fontsize=11, fontweight="bold", pad=14)

    if show_callouts == "front":
        ax.text2D(0.02, 0.85,
                  "STATIONARY WIRE COLUMN (rear 2020 post)\n"
                  "- Vertical cutting wire (gold) stays fixed in X/Y\n"
                  "- Upper MK8 nozzle + lower ceramic bearing guide\n"
                  "- 12 V worm take-up motor at top",
                  transform=ax.transAxes, fontsize=8.0, fontweight="bold", color="#b45309",
                  bbox=dict(boxstyle="round,pad=0.3", fc="#fff9db", ec="#f59f00", lw=0.9))
        ax.text2D(0.02, 0.03,
                  "MOVING X/Y GANTRY (carries the steel blank)\n"
                  "- Y-axis on left 2020 rail -> 95 mm riser -> X-beam over tank\n"
                  "- Workpiece clamp (07) dips the gear blank into the tank\n"
                  "  and feeds it into the stationary cutting wire",
                  transform=ax.transAxes, fontsize=8.0, fontweight="bold", color="#1b5e20",
                  bbox=dict(boxstyle="round,pad=0.3", fc="#ebfbee", ec="#2f9e44", lw=0.9))
    else:
        ax.text2D(0.03, 0.85,
                  "WHY POWER BOX ON REAR RAIL IS CLOSE:\n"
                  "- Power Box sits right beside the rear wire column\n"
                  "- Red line = ~20 cm (8 in) twisted 18 AWG spark lead\n"
                  "  straight to upper MK8 nozzle + workpiece return\n"
                  "- Low inductance (~0.2 uH), zero splash exposure",
                  transform=ax.transAxes, fontsize=8.0, fontweight="bold", color="#b91c1c",
                  bbox=dict(boxstyle="round,pad=0.3", fc="#fff5f5", ec="#e03131", lw=0.9))
        ax.text2D(0.03, 0.03,
                  "REAR DRY RAIL LAYOUT (flanking the center wire post):\n"
                  "- Orange = Power Board Box (11/12) on left side of post\n"
                  "- Blue = Logic Board Box (13/14) on right side of post",
                  transform=ax.transAxes, fontsize=8.0, fontweight="bold", color="#1e3a8a",
                  bbox=dict(boxstyle="round,pad=0.3", fc="#e7f5ff", ec="#2b6cb0", lw=0.9))

ax1 = fig.add_subplot(gs[0, 0], projection="3d")
draw_machine(ax1, elev=24, azim=-58, title="1. Front-Right View: Moving X/Y Gantry + Stationary Wire Head", show_callouts="front")

ax2 = fig.add_subplot(gs[0, 1], projection="3d")
draw_machine(ax2, elev=26, azim=118, title="2. Rear View: Short ~20 cm Spark Lead from Power Box to Wire", show_callouts="rear")

fig.suptitle("Sub-$400 Desktop Wire EDM: Complete Frame, Gantry, Wire Head & Electronics Layout", fontsize=13.5, fontweight="bold", y=0.96)
out = "project files"
plt.savefig(out, dpi=180, facecolor="white")
print("Saved:", out)
