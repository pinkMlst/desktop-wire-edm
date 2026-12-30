import sys; sys.path.insert(0,"project files")
import numpy as np, trimesh, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from shapely.geometry import Polygon
name=sys.argv[1]; axis=int(sys.argv[2]); vals=[float(v) for v in sys.argv[3].split(",")]
m=trimesh.load(name)
fig,axs=plt.subplots(1,len(vals),figsize=(5.5*len(vals),5.5))
for ax,v in zip(np.atleast_1d(axs),vals):
    n=[0,0,0]; n[axis]=1; o=[0,0,0]; o[axis]=v
    s=m.section(o,n)
    if s is None: continue
    for e in s.discrete:
        p=np.asarray(e); cols=[i for i in range(3) if i!=axis]
        ax.plot(p[:,cols[0]],p[:,cols[1]],'-',lw=1)
    ax.set_aspect("equal"); ax.grid(True); ax.set_title(f"{name[-30:]} ax{axis}={v}")
plt.savefig(sys.argv[4],dpi=80)
