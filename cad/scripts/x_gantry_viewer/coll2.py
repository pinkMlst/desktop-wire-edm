import sys, pickle, numpy as np
sys.path.insert(0, "project files")
import build_rev3 as B
from r3_lib import *
M = pickle.load(open("project files","rb"))
p10 = B.build_10(); p08 = B.build_08()
for b in ("ctie_f0",):
    it = p10 ^ from_tm(M[b]); print(b, np.round(to_tm(it).bounds,2).tolist(), round(it.volume(),2))
nut = cyl_y(6.27, 300.0, 302.4, 143.5, 178.0) - cyl_y(3.0, 299, 303.4, 143.5, 178.0)
it = nut ^ from_tm(M["p08f"]); print("nut0 p08f", np.round(to_tm(it).bounds,2).tolist())
for n in ("p08f","dowel0","ctie_f0"):
    print(n, np.round(M[n].bounds,2).tolist())
