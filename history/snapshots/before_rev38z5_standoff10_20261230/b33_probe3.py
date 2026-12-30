import scene_rev3 as S, numpy as np
sc = S.build("plate")
for n,it in sc.items():
    if n.startswith("_"): continue
    bb=it.bb
    if bb[1][2] < 60 and bb[1][1]>300 or n.startswith(("bar","tpl","col","plate01","tpl_bot","uno","shield")):
        print(n, np.round(bb,1).tolist(), it.kind, it.grp)
print(len(sc))
