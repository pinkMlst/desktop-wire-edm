import sys, inspect
sys.path.insert(0, "project files")
import numpy as np, build_rev3 as B, r3_lib as L
src = inspect.getsource(B.build_08c)
markers = [
    "    m -= left_trim\n",
    "    m = m + front_bridge + rear_bridge\n",
    "    m += prism_yz(fill, 143.4, 147.7)\n",
    "    m += box(143.4, 151.2, 179.75, 180.20, 166.20, 166.65)\n",
]
for mk in markers:
    b = src.replace(mk, mk + "    return m\n", 1)
    ns = dict(B.__dict__)
    exec(b, ns)
    m = ns["build_08c"]()
    tm = L.to_tm(m)
    print(mk.strip(), np.round(tm.bounds, 2).tolist(), round(m.volume()/1000, 3), "bodies", len(m.decompose()))
