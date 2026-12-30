import sys; sys.path.insert(0,".")
import numpy as np, build_rev3 as B
from r3_lib import *
eng=to_tm(B.build_08d())
for o in B.ROT:
    t,_=B._orient(eng,o)
    import trimesh
    t.export("/tmp/o35.stl")
    import subprocess
    isl=subprocess.run(["project files","_isup33h.py","/tmp/o35.stl"],capture_output=True,text=True).stdout.strip().splitlines()[-1]
    print(o, B.check_overhangs(t), isl)
