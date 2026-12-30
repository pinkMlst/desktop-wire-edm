import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from iso import *
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import build_rev3 as B
from r3_lib import *
exec(open('project files').read().split('d = build_08d()')[0])
import os
src = os.environ.get('SRC','cur')
if src=='cur': d=B.build_08d()
else:
    import importlib.util
    spec=importlib.util.spec_from_file_location('m', src); M=importlib.util.module_from_spec(spec); spec.loader.exec_module(M); d=M.build_08d()
c=B.build_08c()
fig=plt.figure(figsize=(26,16))
for k,(el,az,lab) in enumerate([(28,-120,'iso front-left'),(28,-60,'iso front-right'),(55,-90,'from above front'),(35,120,'iso rear')]):
    ax=fig.add_subplot(2,4,k+1,projection='3d'); iso(ax,[(d,'#e0b85a')],(150,236,208),118,el,az,lab)
ax=fig.add_subplot(2,4,5); draw(ax,d,'top','top',grid=4)
ax=fig.add_subplot(2,4,6); draw(ax,d,'side','side from +X',grid=4)
ax=fig.add_subplot(2,4,7,projection='3d'); iso(ax,[(d,'#e0b85a')],(150,236,208),118,8,180,'side view')
ax=fig.add_subplot(2,4,8,projection='3d'); iso(ax,[(d,'#e0b85a'),(c,'#2a9d8f')],(150,200,205),50,30,-110,'nose close')
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=75)
