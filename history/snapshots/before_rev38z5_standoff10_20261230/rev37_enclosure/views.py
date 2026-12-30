import sys
sys.path.insert(0,'project files')
import numpy as np, trimesh
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import enclosure37_unified as E
from r3_lib import *
base=to_tm(E.build_base()); lid=to_tm(E.build_lid())
fig,axs=plt.subplots(2,2,figsize=(16,12),dpi=90)
def sec(m, normal, origin):
    s=m.section(plane_origin=origin, plane_normal=normal)
    return s
# cavity view from +Y: slice just inside rim looking at interior. Use projection of edges? simpler: slice at Y = RIM-1 and plot section
for ax,(normal,origin,ix,iy,title) in zip(axs.flat,[
    ([0,1,0],[0,E.RIM-6,0],0,2,'Section looking toward back, Y = rim-6 (inside cavity)'),
    ([0,0,1],[0,0,141.5],0,1,'Horizontal section Z 141.5 (lid boss band)'),
    ([0,1,0],[0,E.Y0+1.0,0],0,2,'Section through back plate Y 341'),
    ([1,0,0],[150,0,0],1,2,'Section X 150 (power bay depth)'),
]):
    for m,c in ((base,'#e8590c'),(lid,'#1c7ed6')):
        s=sec(m,normal,origin)
        if s is None: continue
        for p in s.discrete:
            ax.plot(p[:,ix],p[:,iy],color=c,lw=1)
    ax.set_aspect('equal'); ax.set_title(title); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(E.OUTD+'sections.png')
print('ok', E.RIM, E.Y_IN, E.BD_Y0)
