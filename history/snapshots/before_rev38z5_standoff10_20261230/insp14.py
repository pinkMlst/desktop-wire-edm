
import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc
S = sc.build("plate")
import re
for k, v in S.items():
    if k.startswith("_"): continue
    if re.search(r"mot|motor|worm|gear|pump|shield|uno|wireguard|ug|guide|nozzle|clamp|cjack|tray|nema|p15|p10|p0[1-9]b?$", k):
        bb = v.bb
        print(k, v.kind, [round(float(x),1) for x in bb[0]], [round(float(x),1) for x in bb[1]], "|", (v.label or "")[:50])
