
import sys, types
sys.path.insert(0,'project files')
from pathlib import Path
src = Path('project files').read_text()
# disable front corner trims
src2 = src.replace("    m = m - (left_trim_f ^ front_zone) - (right_trim_f ^ front_zone)\n", "    pass\n", 1)
mod = types.ModuleType('bexp')
mod.__file__ = 'project files'
exec(compile(src2, 'bexp', 'exec'), mod.__dict__)
m = mod.build_08c()
print('bodies', len(m.decompose()), 'vol', round(m.volume()/1000,3), 'bounds', m.bounding_box())
import numpy as np
xs=np.arange(138.0, 162.01, 0.5)
for z0,z1,name in ((180.2,187.8,'shelf'),(168,179.5,'stem'),(98.2,103.2,'boss')):
    print('===', name)
    for y in np.arange(176.0, 183.51, 0.5):
        row=[]
        for x in xs:
            hit=m ^ mod.box(x-0.04,x+0.04,y-0.04,y+0.04,z0,z1)
            row.append('#' if hit.volume()>1e-6 else '.')
        print(f'y{y:6.2f} '+''.join(row))
