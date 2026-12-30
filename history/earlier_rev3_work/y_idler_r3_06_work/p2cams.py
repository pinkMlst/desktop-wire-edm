
import sys
sys.path.insert(0, "project files")
sys.path.insert(0, "project files")
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from render_detail import render, Cam
import scene_rev3 as S
from r3_lib import to_tm
P = to_tm(S.build()["p06"].man)
cams = {"a": (1.0, -0.9, -0.7), "b": (1.0, 0.9, -0.7), "c": (0.8, -0.4, -1.0), "d": (-0.6, -0.9, -0.8)}
fig, axs = plt.subplots(1, 4, figsize=(24, 7))
for ax, (k, c) in zip(axs, cams.items()):
    img, _ = render([(P, "#e07b39")], Cam(c), 800, 700, margin=0.05)
    ax.imshow(img); ax.set_title(k + " " + str(c)); ax.axis("off")
fig.savefig("project files", dpi=80)
