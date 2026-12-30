
import sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
sc = S.build()
for n, it in sc.items():
    if n.startswith("_"): continue
    bb = it.bb
    # items near left side X < 70
    if bb[0][0] < 70:
        print(f"{n:18s} grp={it.grp:2s} X {bb[0][0]:8.2f}..{bb[1][0]:8.2f}  Y {bb[0][1]:8.2f}..{bb[1][1]:8.2f}  Z {bb[0][2]:8.2f}..{bb[1][2]:8.2f}  {it.label}")
