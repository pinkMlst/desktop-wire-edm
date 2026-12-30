
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, cables_rev3 as cb, audit_cables as ac
from r3_lib import *
S = sc.build("plate"); cabs = {c["n"]: c for c in cb.cables()}
tubes = {n: ac.tube_man(c, XC, YT_NOM)[0] for n, c in cabs.items()}
def loc(m):
    b = m.bounding_box(); return [round(x,1) for x in b]
pairs = [("spark_trunk","p11"),("psu_pair","p11")]
for a, n in pairs:
    i = tubes[a] ^ sc.shifted(S[n], XC, YT_NOM)
    print(a, n, round(i.volume(),3), loc(i) if not i.is_empty() else "")
i = tubes["gate_gnd"] ^ tubes["sense_pair"]; print("gate/sense", loc(i))
