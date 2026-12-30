import sys, importlib.util
sys.path.insert(0,"project files")
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
def collisions(scene_mod):
    S = scene_mod.build("plate")
    alln = [n for n in S if not n.startswith("_")]
    out=set()
    for i,a in enumerate(alln):
        for b in alln[i+1:]:
            if frozenset((a,b)) in scene_mod.MATED: continue
            ba, bb = S[a].bb, S[b].bb
            if (ba[1] < bb[0]).any() or (bb[1] < ba[0]).any(): continue
            if (S[a].man ^ S[b].man).volume() > 0.01: out.add(tuple(sorted((a,b))))
    return len(alln), out
spec = importlib.util.spec_from_file_location("scene_old", "project files")
n1, c1 = collisions(sc)
print("current scene items", n1, "collisions", len(c1))
inv = [p for p in c1 if any(k in p[0]+p[1] for k in ("p08c","p08d"))]
print("collisions involving p08c/p08d:", inv)
# compare with old build: swap in old geometry
spec2 = importlib.util.spec_from_file_location("old_build", "project files")
OB = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(OB)
S = sc.build("plate")
old = {"p08c": OB.build_08c(), "p08d": OB.build_08d()}
alln=[n for n in S if not n.startswith("_")]
for k,m in old.items():
    hits=[]
    for n in alln:
        if n==k or frozenset((k,n)) in sc.MATED: continue
        v=(m ^ S[n].man).volume()
        if v>0.01: hits.append((n, round(v,3)))
    print("old", k, "overlaps", hits)
for k in ("p08c","p08d"):
    hits=[]
    for n in alln:
        if n==k or frozenset((k,n)) in sc.MATED: continue
        v=(S[k].man ^ S[n].man).volume()
        if v>0.01: hits.append((n, round(v,3)))
    print("new", k, "overlaps", hits, "bbox", np.round(S[k].bb,2).tolist())
