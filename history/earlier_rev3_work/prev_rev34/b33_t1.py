
import sys; sys.path.insert(0,"project files")
import rev33_parts as R, numpy as np
from r3_lib import *
import build_rev3 as B
for nm, fn, ori in (("13",R.build_13,"yfront"),("14",R.build_14,"yrear"),("11",R.build_11,"yfront"),("12",R.build_12,"yrear"),("15a",R.build_15a,"flat"),("15b",R.build_15b,"upside"),("17b",R.build_17b,"yfront")):
    m = fn(); eng = to_tm(m)
    tm, b0 = B._orient(eng, ori)
    print(nm, "wt", tm.is_watertight, "bodies", len(tm.split(only_watertight=False)), "ext", np.round(tm.extents,1).tolist(), "vol", round(eng.volume/1000,1), "ovh", B.check_overhangs(tm), "eng", np.round(eng.bounds,1).tolist())
