
import sys, types
sys.path.insert(0,'project files')
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
import r3_lib as L
src = Path('project files').read_text()
src2 = src.replace("    m = m - (left_trim_f ^ front_zone) - (right_trim_f ^ front_zone)\n", "    pass\n", 1)
mod = types.ModuleType('bexp')
mod.__file__ = 'project files'
exec(compile(src2, 'bexp', 'exec'), mod.__dict__)
c=L.to_tm(mod.build_08c())
d=L.to_tm(mod.build_08d())
def proj(mesh, ix, iy, order_axis):
    tri=mesh.triangles
    order=np.argsort(tri[:,:,order_axis].mean(axis=1))
    return [np.c_[t[:,ix], t[:,iy]] for t in tri[order]]
fig,axs=plt.subplots(1,3,figsize=(16,6))
axs[0].add_collection(PolyCollection(proj(d,0,1,2), facecolor='#4aa3df', edgecolor='none', alpha=0.9))
axs[0].add_collection(PolyCollection(proj(c,0,1,2), facecolor='#2ca02c', edgecolor='none', alpha=0.7))
axs[0].set_xlim(134,166); axs[0].set_ylim(160,212); axs[0].set_aspect('equal'); axs[0].set_title('top'); axs[0].grid(True)
axs[1].add_collection(PolyCollection(proj(d,1,2,0), facecolor='#4aa3df', edgecolor='#123', linewidth=0.05, alpha=0.9))
axs[1].add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#083b08', linewidth=0.05, alpha=0.75))
axs[1].set_xlim(215,160); axs[1].set_ylim(155,230); axs[1].set_aspect('equal'); axs[1].set_title('side'); axs[1].grid(True)
axs[2].add_collection(PolyCollection(proj(c,1,2,0), facecolor='#2ca02c', edgecolor='#083b08', linewidth=0.12))
axs[2].set_xlim(190,164); axs[2].set_ylim(164,190); axs[2].set_aspect('equal'); axs[2].set_title('ear'); axs[2].grid(True)
fig.tight_layout(); fig.savefig('project files', dpi=140)
print('ok')
