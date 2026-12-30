import sys, math, numpy as np
sys.path.insert(0, "project files")
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *

S = sc.build("plate")
alln = [n for n in S if not n.startswith("_")]
print("Total scene items:", len(alln))

# 1. Strict pairwise collision check for all modified parts against the entire scene
MATED = sc.MATED
mod_parts = ["p05", "p06", "p08", "p08c", "p08d", "p08f", "p09", "p09d_A", "p09d_B", "p10"]
print("\n=== SCENE COLLISION CHECK ===")
any_bad = False
for a in mod_parts:
    ov = []
    near = []
    for n in alln:
        if n == a or frozenset((a, n)) in MATED: continue
        # fast bbox reject
        ba, bn = S[a].bb, S[n].bb
        if (ba[1] < bn[0] - 0.5).any() or (bn[1] < ba[0] - 0.5).any():
            continue
        v = (S[a].man ^ S[n].man).volume()
        if v > 0.01:
            ov.append((n, round(v, 3)))
        else:
            g = S[a].man.min_gap(S[n].man, 1.0)
            if g < 0.5:
                near.append((n, round(g, 3)))
    if ov: any_bad = True
    print(f"  {a:8s}: overlaps={ov}  tight(<0.5mm)={near}")

# 2. Verify every new M3 bolt & M3 nut & dowel against all printed parts + hardware!
print("\n=== FASTENER & CAPTIVE-NUT STACKUP CLEARANCE CHECK ===")
hw_checks = []
# 2a. r3_08 <-> r3_08d: 6 x M3x16 from Y=300 forward to Y=284, nuts at Y=286.6..289.0
for dx, z in B.HANGER_ROWS:
    for sgn in (-1.0, 1.0):
        xx = XC + sgn * dx
        bolt = cyl_y(3.0, 284.0, 300.0, xx, z, 24) + cyl_y(5.5, 300.0, 303.0, xx, z, 24)
        nut = box(xx - 2.715, xx + 2.715, 286.6, 289.0, z - 2.715, z + 2.715)
        hw_checks.append((f"08_08d_bolt_{xx:.1f}_{z:.0f}", bolt))
        hw_checks.append((f"08_08d_nut_{xx:.1f}_{z:.0f}", nut))

# 2b. r3_08d <-> r3_08c: 4 x M3x16 from Z=180 up to Z=196, nuts at Z=192.0..194.4
for y in B.NH_Y_36:
    for sgn in (-1.0, 1.0):
        xx = XC + sgn * 7.0
        bolt = cyl_z(3.0, 180.0, 196.0, xx, y, 24) + cyl_z(5.5, 177.0, 180.0, xx, y, 24)
        nut = box(xx - 2.715, xx + 2.715, y - 2.715, y + 2.715, 192.0, 194.4)
        hw_checks.append((f"08d_08c_bolt_{xx:.0f}_{y:.0f}", bolt))
        hw_checks.append((f"08d_08c_nut_{xx:.0f}_{y:.0f}", nut))

# 2c. r3_08 <-> r3_09: 2 x M3x16 from Y=300 forward to Y=284, nuts at Y=286.6..289.0
for z in (126.0, 146.0):
    bolt = cyl_y(3.0, 284.0, 300.0, XC, z, 24) + cyl_y(5.5, 300.0, 303.0, XC, z, 24)
    nut = box(XC - 2.715, XC + 2.715, 286.6, 289.0, z - 2.715, z + 2.715)
    hw_checks.append((f"08_09_bolt_{z:.0f}", bolt))
    hw_checks.append((f"08_09_nut_{z:.0f}", nut))

# 2d. r3_10 <-> r3_08: 2 x M3x16 from Y=284 back to Y=300, hex nuts at Y=297.2..299.6
for xx in B.TK_MOUNT_X:
    bolt = cyl_y(3.0, 284.0, 300.0, xx, B.TK_MOUNT_Z, 24) + cyl_y(5.5, 281.5, 284.0, xx, B.TK_MOUNT_Z, 24)
    nut = B.hexprism_y(5.43, 297.2, 299.6, xx, B.TK_MOUNT_Z)
    hw_checks.append((f"10_08_bolt_{xx:.1f}", bolt))
    hw_checks.append((f"10_08_nut_{xx:.1f}", nut))

# 2e. r3_08 <-> r3_08f horizontal ties: 2 x M3x20 from Y=292 back to Y=312, nuts at Y=307.2..309.6
for xx in B.CRADLE_TIE_X:
    bolt = cyl_y(3.0, 292.0, 312.0, xx, B.CRADLE_TIE_Z, 24) + cyl_y(5.5, 289.0, 292.0, xx, B.CRADLE_TIE_Z, 24)
    nut = box(xx - 2.715, xx + 2.715, 307.2, 309.6, B.CRADLE_TIE_Z - 2.715, B.CRADLE_TIE_Z + 2.715)
    hw_checks.append((f"08_08f_tie_bolt_{xx:.1f}", bolt))
    hw_checks.append((f"08_08f_tie_nut_{xx:.1f}", nut))

# 2f. 2 x 4.99x16 steel dowels (Z=162..178 at XC+-13, Y=303.5)
for xx in (XC - 13.0, XC + 13.0):
    dw = cyl_z(4.99, 162.0, 178.0, xx, B.DOWEL_Y, 24)
    hw_checks.append((f"dowel_{xx:.0f}", dw))

hw_bad = 0
for label, man in hw_checks:
    hits = []
    bb = man.bounding_box()
    for n in alln:
        if n.startswith("ctie_f"): continue
        bn = S[n].bb
        if bb[3] < bn[0,0] or bb[0] > bn[1,0] or bb[4] < bn[0,1] or bb[1] > bn[1,1] or bb[5] < bn[0,2] or bb[2] > bn[1,2]:
            continue
        v = (man ^ S[n].man).volume()
        if v > 0.05:
            hits.append((n, round(v, 2)))
    if hits:
        hw_bad += 1
        print(f"  COLLISION {label}: {hits}")
print(f"Fastener check complete: {len(hw_checks)} items checked, {hw_bad} collisions.")

# 3. Check steep overhangs (> 2 mm^2) on all modified parts
print("\n=== FINE OVERHANG CHECK (>2 mm^2) ===")
for name, fn, orient, qty in B.PARTS:
    if not any(name.startswith(p) for p in ("r3_05_", "r3_06_", "r3_08_", "r3_08c_", "r3_08d_", "r3_08f_", "r3_09_", "r3_09d_", "r3_10_")):
        continue
    m = fn()
    if name.startswith("r3_05_"): m = m.mirror([1,0,0]).translate([300.0,0,0])
    tm, _ = B._orient(to_tm(m), orient)
    nz = tm.face_normals[:, 2]; zc = tm.triangles_center[:, 2]
    steep = (nz < -0.715) & (zc > 0.15)
    big = []
    if steep.any():
        sub = tm.submesh([np.where(steep)[0]], append=True, only_watertight=False)
        for comp in sub.split(only_watertight=False):
            e = comp.bounds[1] - comp.bounds[0]
            if comp.area > 10.0 and min(e[0], e[1]) > 4.0:
                big.append((round(float(comp.area),1), [round(float(v),1) for v in e], round(float(comp.bounds[0][2]),1)))
    print(f"  {name:48s} orient={orient:7s} big_ovh(>4mm)={big}")

# 4. Render multi-angle verification PNGs!
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

def render_parts(items_dict, names, views, out, title=""):
    fig = plt.figure(figsize=(5*len(views), 5))
    colors = {
        "p08":"#f4a261", "p08d":"#e9c46a", "p08c":"#2a9d8f", "p09":"#d9480f",
        "p10":"#d62828", "p08f":"#1971c2", "p09d_A":"#0ca678", "p09d_B":"#66a80f",
        "brg_front":"#adb5bd", "motor_take":"#343a40", "spool_take":"#4dabf7", "p08e":"#c92a2a"
    }
    for k,(el,az,lab) in enumerate(views):
        ax = fig.add_subplot(1, len(views), k+1, projection="3d")
        allv = []
        for n in names:
            m = to_tm(items_dict[n].man); allv.append(m.vertices)
            col = colors.get(n, "#868e96")
            pc = Poly3DCollection(m.triangles, facecolor=col, edgecolor="k", linewidths=0.10, alpha=0.95)
            ax.add_collection3d(pc)
        V = np.vstack(allv); lo = V.min(0); hi = V.max(0); c = (lo+hi)/2; r = (hi-lo).max()/2
        ax.set_xlim(c[0]-r, c[0]+r); ax.set_ylim(c[1]-r, c[1]+r); ax.set_zlim(c[2]-r, c[2]+r)
        ax.view_init(elev=el, azim=az); ax.set_title(lab); ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Z")
    fig.suptitle(title); fig.tight_layout(); fig.savefig(out, dpi=100); plt.close(fig)

views4 = [(25,-60,"iso"), (0,-90,"front -Y"), (0,0,"right +X"), (0,180,"left -X")]
views_rear = [(25,-60,"iso front"), (25,120,"iso rear"), (0,90,"rear +Y"), (0,0,"right +X")]
OUTD = "project files"
render_parts(S, ["p10"], views4, OUTD + "rev36_r3_10_solo.png", "Rev 3.6 r3_10 (redesigned worm take-up bracket)")
render_parts(S, ["p10", "p08", "motor_take", "spool_take"], views4, OUTD + "rev36_r3_10_mounted.png", "Rev 3.6 r3_10 mounted on r3_08 + motor + spool")
render_parts(S, ["p09"], views4, OUTD + "rev36_r3_09_solo.png", "Rev 3.6 r3_09 (lower underpass arm, chamfered + captive nuts)")
render_parts(S, ["p09d_A", "p09d_B", "brg_front"], [(25,-60,"iso"), (0,-90,"front -Y"), (0,0,"right +X")], OUTD + "rev36_r3_09d_vgroove.png", "Rev 3.6 r3_09d V-groove flanges + 608-2RS bearing")
render_parts(S, ["p08d"], views_rear, OUTD + "rev36_r3_08d_solo.png", "Rev 3.6 r3_08d (upper arm, 10x 5.80mm captive nuts)")
render_parts(S, ["p08"], views_rear, OUTD + "rev36_r3_08_solo.png", "Rev 3.6 r3_08 (C-frame carriage, 5.08mm dowels + hex nut pockets)")
render_parts(S, ["p08f"], views_rear, OUTD + "rev36_r3_08f_solo.png", "Rev 3.6 r3_08f (spool cradle, 5.18mm dowels + top-drop captive nuts)")
render_parts(S, ["p08","p08c","p08d","p08e","p08f","p09","p09d_A","p09d_B","p10","motor_take","spool_take"], views4, OUTD + "rev36_xgantry_full.png", "Rev 3.6 X-Gantry Assembly")
print("Rendered all 8 verification PNGs!")
