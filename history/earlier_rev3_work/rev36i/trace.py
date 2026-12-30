import sys, inspect
sys.path.insert(0, "project files")
import numpy as np, build_rev3 as B, r3_lib as L
src = inspect.getsource(B.build_08c)
a = src.replace("    before_plan = m\n", "    return m\n", 1)
ns = dict(B.__dict__)
exec(a, ns)
m = ns["build_08c"]()
print("before clip", np.round(L.to_tm(m).bounds, 2).tolist(), round(m.volume()/1000, 3))
b = src.replace("    m = (m ^ zone_plan ^ keep_xy) + (m - zone_plan)\n", "    m = (m ^ zone_plan ^ keep_xy) + (m - zone_plan)\n    return m\n", 1)
ns = dict(B.__dict__)
exec(b, ns)
m = ns["build_08c"]()
print("after clip", np.round(L.to_tm(m).bounds, 2).tolist(), round(m.volume()/1000, 3), len(m.decompose()))
