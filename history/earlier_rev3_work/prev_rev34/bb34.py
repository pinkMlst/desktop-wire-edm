import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc
S=sc.build("plate")
for n,it in S.items():
    if n.startswith("_"): continue
    b=it.bb
    print(f"{n:18s} {it.grp:2s} {it.ui[:14]:14s} "+" ".join(f"{v:7.1f}" for v in list(b[0])+list(b[1])))
