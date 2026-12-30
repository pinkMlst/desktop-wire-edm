import pickle, numpy as np, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
M = pickle.load(open("project files","rb"))
print(sorted(M.keys()))
def draw(names, views, out, title=""):
    fig = plt.figure(figsize=(6*len(views), 6))
    for k,(el,az,lab) in enumerate(views):
        ax = fig.add_subplot(1, len(views), k+1, projection="3d")
        allv = []
        for n in names:
            m = M[n]; allv.append(m.vertices)
            col = "#e8590c" if n.startswith("p") else ("#f59f00" if "wire" in n else "#868e96")
            if n in ("p08","p08d"): col = "#f4a261" if n=="p08" else "#e9c46a"
            if n == "p10": col = "#d62828"
            if n == "p08c": col = "#2a9d8f"
            pc = Poly3DCollection(m.triangles, facecolor=col, edgecolor="k", linewidths=0.15, alpha=0.95)
            ax.add_collection3d(pc)
        V = np.vstack(allv); lo = V.min(0); hi = V.max(0); c = (lo+hi)/2; r = (hi-lo).max()/2
        ax.set_xlim(c[0]-r, c[0]+r); ax.set_ylim(c[1]-r, c[1]+r); ax.set_zlim(c[2]-r, c[2]+r)
        ax.view_init(elev=el, azim=az); ax.set_title(lab + " (X right-ish, Y depth)"); ax.set_xlabel("X"); ax.set_ylabel("Y"); ax.set_zlabel("Z")
    fig.suptitle(title); fig.tight_layout(); fig.savefig(out, dpi=90)
names = sys.argv[1].split(",")
draw(names, [(25,-60,"iso"), (0,-90,"front -Y"), (0,0,"right +X"), (0,180,"left -X")], sys.argv[2])
