
import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc
from collections import defaultdict
S = sc.build("plate")
d = defaultdict(list)
for k, v in S.items():
    if k.startswith("_"): continue
    d[(v.ui, v.grp)].append(k + ":" + v.kind)
for k, v in d.items(): print(k, len(v), " ".join(v)[:700])
