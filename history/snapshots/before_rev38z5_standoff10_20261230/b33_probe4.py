import scene_rev3 as S, numpy as np
sc = S.build("plate")
for n,it in sc.items():
    if n.startswith("_"): continue
    if it.grp in ("x","span") or n.startswith(("spool","shelf","cradle","F1","f1","fair","p17","p08","wire")):
        print(n, np.round(it.bb,1).tolist(), it.kind, it.grp)
