import pickle, numpy as np, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
M = pickle.load(open("project files","rb"))
# usage: sec.py axis value names out [lims]
ax_, val, names, out = sys.argv[1], float(sys.argv[2]), sys.argv[3].split(","), sys.argv[4]
axi = {"x":0,"y":1,"z":2}[ax_]
keep = [i for i in range(3) if i != axi]
labs = {0:"X",1:"Y",2:"Z"}
fig, ax = plt.subplots(figsize=(11, 9))
cols = ["#d62828","#f4a261","#e9c46a","#2a9d8f","#264653","#6a4c93","#555555","#1d3557","#888888","#000000"]
n = np.zeros(3); n[axi] = 1
for k, nm in enumerate(names):
    m = M[nm]
    o = np.zeros(3); o[axi] = val
    s = m.section(plane_origin=o, plane_normal=n)
    if s is None: continue
    for p in s.discrete:
        ax.plot(p[:, keep[0]], p[:, keep[1]], color=cols[k % len(cols)], lw=1.2, label=nm)
    ax.plot([], [], color=cols[k % len(cols)], label=nm)
ax.set_aspect("equal"); ax.grid(True, which="both", alpha=0.4); ax.minorticks_on()
ax.set_xlabel(labs[keep[0]]); ax.set_ylabel(labs[keep[1]])
if len(sys.argv) > 5:
    a,b,c,d = map(float, sys.argv[5].split(",")); ax.set_xlim(a,b); ax.set_ylim(c,d)
h, l = ax.get_legend_handles_labels(); u = dict(zip(l, h)); ax.legend(u.values(), u.keys(), fontsize=8)
ax.set_title(f"section {ax_}={val}")
fig.tight_layout(); fig.savefig(out, dpi=100)
