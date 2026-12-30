import sys, numpy as np
sys.path.insert(0, "project files")
import build_rev3 as B, scene_rev3 as sc, takeup34 as TK
from r3_lib import *

S = sc.build("plate")
for k in ["p08", "p08c", "p08d", "p08e", "p08f", "p09", "p09b", "p09d_A", "p09d_B", "p10", "motor_take", "shaft_take", "spool_take", "brg_front", "nozzle_power"]:
    bb = S[k].bb
    print(f"{k:14s}: X[{bb[0,0]:6.2f},{bb[1,0]:6.2f}] Y[{bb[0,1]:6.2f},{bb[1,1]:6.2f}] Z[{bb[0,2]:6.2f},{bb[1,2]:6.2f}]")

# Check wire_fan X extent at Y=186, 198 (08c bolts) and Y=286..290 (08d flange captive nuts)
wf_arm = wire_fan(False)
for y0, y1, z0, z1, label in [
    (183.0, 201.0, 188.0, 196.0, "08d nozzle-mount zone"),
    (284.0, 292.0, 190.0, 224.0, "08d rear flange zone"),
    (240.0, 292.0, 123.0, 188.0, "p10 zone"),
]:
    sl = wf_arm ^ box(100, 200, y0, y1, z0, z1)
    if sl.volume() > 0:
        b = sl.bounding_box()
        print(f"wire_fan in {label}: X[{b[0]:.2f},{b[3]:.2f}] Y[{b[1]:.2f},{b[4]:.2f}] Z[{b[2]:.2f},{b[5]:.2f}]")
    else:
        print(f"wire_fan in {label}: EMPTY")

# Check r3_08c nozzle boss wall thickness around M6 shank (d=6.0 -> r=3.0, bore=6.8 -> r=3.4)
# nozzle_boss: X XC-10..XC+10, Y YW-6..YW+20, Z LEDGE_Z-3..LEDGE_Z+POCKET_D
print(f"LEDGE_Z={LEDGE_Z}, POCKET_D={POCKET_D}, YW={YW}, hex pocket top={LEDGE_Z+POCKET_D}")
print(f"08c nozzle boss Y: {YW-6.0}..{YW+20.0} (front wall = 6.0 - 3.4 = {6.0-3.4:.2f} mm around 6.8 bore; M6 shank r=3.0 -> 3.0mm)")

# Check r3_09 overhangs in xface orientation
p09_tm = to_tm(B.build_09())
tm09, _ = B._orient(p09_tm, "xface")
nz = tm09.face_normals[:, 2]; zc = tm09.triangles_center[:, 2]
steep = (nz < -0.715) & (zc > 0.15)
if steep.any():
    sub = tm09.submesh([np.where(steep)[0]], append=True, only_watertight=False)
    print("r3_09 steep overhangs in xface (print Z = eng X - 140):")
    for comp in sub.split(only_watertight=False):
        if comp.area > 1.0:
            b = comp.bounds
            print(f"  area={comp.area:.1f} print_bb=X[{b[0,0]:.1f},{b[1,0]:.1f}] Y[{b[0,1]:.1f},{b[1,1]:.1f}] Z[{b[0,2]:.1f},{b[1,2]:.1f}] (eng X={b[0,2]+140:.1f})")

# Check r3_08f web Z at Y=300..308
for y in (300.0, 303.0, 306.0, 310.0):
    sl = S["p08f"].man ^ box(125, 175, y, y+0.5, 167, 230)
    b = sl.bounding_box()
    print(f"p08f at Y={y}: Z[{b[2]:.2f},{b[5]:.2f}]")

# Render before PNGs of r3_09 and r3_10
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def render_parts(items_dict, names, views, out, title=""):
    fig = plt.figure(figsize=(5*len(views), 5))
    colors = {"p08":"#f4a261","p08d":"#e9c46a","p08c":"#2a9d8f","p09":"#d9480f","p10":"#d62828","p08f":"#1971c2","motor_take":"#343a40","spool_take":"#4dabf7"}
    for k,(el,az,lab) in enumerate(views):
        ax = fig.add_subplot(1, len(views), k+1, projection="3d")
        allv = []
        for n in names:
            m = to_tm(items_dict[n].man); allv.append(m.vertices)
            col = colors.get(n, "#868e96")
            pc = Poly3DCollection(m.triangles, facecolor=col, edgecolor="k", linewidths=0.12, alpha=0.95)
            ax.add_collection3d(pc)
        V = np.vstack(allv); lo = V.min(0); hi = V.max(0); c = (lo+hi)/2; r = (hi-lo).max()/2
        ax.set_xlim(c[0]-r, c[0]+r); ax.set_ylim(c[1]-r, c[1]+r); ax.set_zlim(c[2]-r, c[2]+r)
        ax.view_init(elev=el, azim=az); ax.set_title(lab); ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Z")
    fig.suptitle(title); fig.tight_layout(); fig.savefig(out, dpi=90); plt.close(fig)

views = [(25,-60,"iso"), (0,-90,"front -Y"), (0,0,"right +X"), (0,180,"left -X")]
render_parts(S, ["p09"], views, "project files", "r3_09 BEFORE")
render_parts(S, ["p10", "p08", "motor_take", "spool_take"], views, "project files", "r3_10 BEFORE")
print("Rendered before PNGs")
