import sys
sys.path.insert(0, "project files"); sys.path.insert(0, "project files")
import numpy as np, trimesh, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
import scene_rev3 as S
from r3_lib import to_tm
from render_detail import render, Cam
sc = S.build("plate")
def T(n): return to_tm(sc[n].man)
def crop(m, lo, hi):
    b = trimesh.creation.box(extents=np.array(hi) - np.array(lo)); b.apply_translation((np.array(hi) + np.array(lo)) / 2)
    return trimesh.boolean.intersection([m, b])
items = [(T("p05"), "#d9480f"), (T("p05b"), "#d9a441"), (crop(T("tank"), [236, 110, -3], [252, 215, 101]), "#a5d8ff"),
         (crop(T("tank_rim"), [236, 110, 80], [254, 215, 103]), "#d0bfff"), (crop(T("utable"), [200, 98.75, 33], [243.8, 218.75, 41]), "#ced4da")]
cams = [(-1, -1, 0.6), (-1, 1, 0.6), (-1, -0.4, 0.5), (-0.6, -1, 0.8)]
fig, axs = plt.subplots(2, 2, figsize=(16, 12))
for ax, d in zip(axs.ravel(), cams):
    img, _ = render(items, Cam(d), 800, 600, margin=0.05); ax.imshow(img); ax.set_title(str(d))
plt.savefig("project files")
