""" detailed figure: unified enclosure with the internal lid busbar."""
import sys
sys.path.insert(0, "project files")
sys.path.insert(0, "project files")
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from render_detail import render, Cam, items_base, items_boards, hexrgb
import enclosure37_unified as E
from r3_lib import to_tm

LID = trimesh.load(E.OUTD + "r3_17b_unified_enclosure_lid_x1.stl")
HW = E.busbar_hardware(10.0, 4)
def hw_items(bolt_len=10.0):
    return [(to_tm(m), c) for n, (m, c, l) in E.busbar_hardware(bolt_len, 4).items()]

def flip_lid(items):
    """rotate lid + hardware 180 deg about Z through the enclosure centre, then shift it to the +X side of the base"""
    R = trimesh.transformations.rotation_matrix(np.pi, [0, 0, 1], [150.0, 362.1, 105.0])
    out = []
    for m, c in items:
        mm = m.copy(); mm.apply_transform(R); mm.apply_translation((190.0, 0, 0)); out.append((mm, c))
    return out

def section_xz(mesh, x, keep_below=True):
    """cap a mesh at plane X = x"""
    n = (-1, 0, 0) if keep_below else (1, 0, 0)
    return mesh.slice_plane([x, 0, 0], n, cap=True)

FW, FH = 2600, 1700
fig = plt.figure(figsize=(FW / 100, FH / 100), dpi=100)
fig.patch.set_facecolor("white")

def panel(rect, items, cam, margin=0.06, bounds_pts=None):
    x, y, w, h = rect
    ax = fig.add_axes([x / FW, y / FH, w / FW, h / FH])
    img, px = render(items, cam, int(w), int(h), margin=margin, bounds_pts=bounds_pts)
    ax.imshow(img, interpolation="bilinear")
    ax.set_xlim(0, w); ax.set_ylim(h, 0); ax.axis("off"); ax.set_clip_on(False)
    return ax, px

def title(x, y, text):
    fig.text(x / FW, y / FH, text, fontsize=18, fontweight="bold", color="#1f2933", ha="left", va="bottom")

def lab(ax, px, p, xy, text, color="#1f2933", ha="center", fs=13):
    tx, ty = px(p)
    ax.annotate(text, xy=(tx, ty), xytext=xy, textcoords="data", fontsize=fs, color=color, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=color, lw=1.0, shrinkA=4, shrinkB=2),
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.9), zorder=5)

fig.text(0.5, 0.972, "Wire EDM unified 3-board enclosure: r3_17b lid with internal +12V / GND stud busbar (Logic side)", fontsize=24, fontweight="bold", ha="center", color="#111")
fig.text(0.5, 0.945, "Two M3 studs on the inner face of the lid, Logic bay (-X): +12V at X 90.0, Z 124.0 and GND at X 90.0, Z 83.0 (41.0 apart), with a 2.4 mm insulating divider between them.",
         fontsize=13.5, ha="center", color="#444")
fig.text(0.5, 0.925, "M3 socket-cap bolts enter from the flat outer face; heads sit 1.2 mm recessed in dia 6.2 x 4.2 counterbores, covered with electrical tape. Shown with M3x10 bolts, 4 x 0.88 mm ring terminals and an M3 nut on each stud.",
         fontsize=12.5, ha="center", color="#666")

# Panel 1: lid inner face
title(40, 1470, "1   Lid inner face (looking from inside, -Y side)")
lid_in = [(LID, "#f6c89a")] + hw_items()
ax, px = panel((20, 800, 1260, 660), lid_in, Cam((0.55, -1.0, 0.45)), margin=0.12)
lab(ax, px, (90, 377, 124), (1010, 80), "+12V stud: boss dia 12.0\nX 90.0, Z 124.0", color="#b02a2a")
lab(ax, px, (90, 377, 83), (1010, 560), "GND stud: boss dia 12.0\nX 90.0, Z 83.0", color="#1f2933")
lab(ax, px, (80, 371, 103.5), (250, 600), "Insulating divider, 2.4 thick\n10.5 inward, tip Y 370.9", color="#7a3e12")
lab(ax, px, (93, 372, 126), (1050, 250), "M3 nut + 4 ring lugs\nper stud", color="#0b4f8a")
lab(ax, px, (90, 379.4, 141.4), (560, 40), "Lid screw hole (top band)", color="#6b2d7a")
lab(ax, px, (150, 381.4, 100), (640, 620), "Vents over Power bay", color="#7a3e12")

# Panel 2: outer face
title(1340, 1470, "2   Lid outer face (flat, prints face-down)")
ax, px = panel((1320, 800, 1260, 660), [(LID, "#f6c89a")], [(LID, "#f6c89a")] and Cam((0.35, 1.0, 0.35)), margin=0.12)
lab(ax, px, (90, 384.2, 124), (980, 80), "+12V counterbore\ndia 6.2 x 4.2 deep", color="#b02a2a")
lab(ax, px, (90, 384.2, 83), (980, 580), "GND counterbore\ndia 6.2 x 4.2 deep", color="#1f2933")
lab(ax, px, (90, 382, 124), (200, 120), "Cap head recessed 1.2 mm\nunder electrical tape", color="#0b4f8a")
lab(ax, px, (147, 384.2, 105), (700, 600), "Power bay vents", color="#7a3e12")
lab(ax, px, (205, 384.2, 104), (420, 620), "Uno bay vents", color="#7a3e12")

# Panel 3: exploded, lid lifted, looking into logic bay
title(40, 720, "3   Exploded: lid turned around beside the base, busbar facing the viewer")
items = items_base() + items_boards() + flip_lid([(LID, "#f6c89a")] + hw_items())
ax, px = panel((20, 40, 1260, 670), items, Cam((0.35, 1.0, 0.55)), margin=0.08)
lab(ax, px, (400, 352.5, 124), (150, 60), "+12V stud + nut", color="#b02a2a")
lab(ax, px, (400, 352.5, 83), (150, 330), "GND stud + nut", color="#1f2933")
lab(ax, px, (410, 353.3, 103.5), (120, 200), "Divider", color="#7a3e12")
lab(ax, px, (88, 360, 110), (120, 120), "Logic board + Pico\n(tallest: Pico USB shell, Y 363.0)", color="#1f6f4a")
lab(ax, px, (147, 372, 110), (520, 620), "Power bay", color="#9a4f12")
lab(ax, px, (206, 372, 105), (300, 620), "Uno + CNC Shield", color="#0b5d6b")

# Panel 4: section through the studs, X = 90, looking from +X
title(1340, 720, "4   Section through both studs (cut at X 90), M3x10")
cut_items = []
base_tm = trimesh.load(E.OUTD + "r3_17a_unified_enclosure_base_x1.stl")
for m, c in [(base_tm, "#f0a35e"), (LID, "#f6c89a")] + hw_items() + items_boards(("logic",)):
    s = section_xz(m, 90.0, keep_below=True)
    if s is not None and len(s.faces):
        cut_items.append((s, c))
ax, px = panel((1330, 60, 1240, 650), cut_items, Cam((1.0, 0.0, 0.0), (0, 0, 1)), margin=0.08)
# labels in section: camera looks -X, so screen horizontal is Y? check later
lab(ax, px, (90, 382.1, 124), (1010, 90), "Counterbore 4.2 deep,\n3.0 web, boss face Y 377.0", color="#b02a2a", fs=12.5)
lab(ax, px, (90, 370.9, 103.5), (1050, 330), "Divider tip Y 370.9", color="#7a3e12", fs=12.5)
lab(ax, px, (90, 370.0, 124), (1010, 200), "M3x10 tip Y 370.0", color="#0b4f8a", fs=12.5)
lab(ax, px, (90, 360.3, 110), (180, 560), "Pico Y 360.3", color="#1f6f4a", fs=12.5)

fig.savefig(E.OUTD + "unified_enclosure_detailed.png", dpi=100)
print("saved")
