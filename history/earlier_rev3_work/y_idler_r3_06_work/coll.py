
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
from manifold3d import Manifold
sc = S.build()
names = [n for n in sc if not n.startswith("_")]
# Y travel: table group dy = yt - YT_NOM, yt from 45 to 152.5
from r3_lib import YT_NOM
dys = np.linspace(45.0 - YT_NOM, 152.5 - YT_NOM, 45)
print("dy range", dys[0], dys[-1])
p06 = sc["p06"]
hits = {}
near = {}
for dy in dys:
    a = p06.man.translate([0, dy, 0])
    abb = np.array(a.bounding_box()).reshape(2, 3)
    for n in names:
        if n == "p06": continue
        it = sc[n]
        for dx in ([-73.0, 0.0, 73.0] if it.grp == "x" else [0.0]):
            b = it.man.translate([dx, dy if it.grp == "y" else 0.0, 0])
            bb = np.array(b.bounding_box()).reshape(2, 3)
            if np.any(bb[0] > abb[1] + 3) or np.any(bb[1] < abb[0] - 3): continue
            inter = (a ^ b).volume()
            if inter > 1e-6:
                hits.setdefault(n, []).append((round(dy,2), round(dx,1), round(inter, 3)))
            else:
                # gap estimate via minkowski? use distance between meshes
                d = trimesh.proximity.closest_point(to_tm(b), to_tm(a).vertices[::max(1, len(to_tm(a).vertices)//400)])[1].min()
                near[n] = min(near.get(n, 1e9), float(d))
print("COLLISIONS:", hits if hits else "none")
for n, d in sorted(near.items(), key=lambda kv: kv[1])[:15]:
    print(f"nearest gap {n:16s} {d:.2f} mm")

# captive slot width and leg seat check vs old
old = trimesh.load("project files")
