
import sys; sys.path.insert(0,'project files')
import numpy as np, scene_rev3 as sc
from r3_lib import *
import audit_rev3 as A
variant = sys.argv[1] if len(sys.argv)>1 else 'plate'
S = sc.build(variant)
ys = list(np.linspace(YT_MIN, YT_MAX, 12))
skip=None
if variant=='small':
    def skip(a,b,xw,yt): return "wire_cut" in (a,b) and "crossbar" in (a,b)
for xs in (np.arange(70,76.1,0.5), np.arange(220.5,230.1,0.5)):
    for x in xs:
        bad = A.run(S, [(float(x), float(y)) for y in ys], skip=skip)
        real = {k:v for k,v in bad.items() if k[2]!='KERF'}
        print(variant, 'Xw', x, 'OK' if not real else 'COLLIDE '+', '.join(f"{k[0]}-{k[1]}" for k in real))
