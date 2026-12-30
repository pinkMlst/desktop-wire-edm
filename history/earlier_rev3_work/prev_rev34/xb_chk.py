import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc
S=sc.build("small")
for a in ("crossbar","cbscrew0","cbscrew1","cbnut0","cbnut1","blank"):
    print(a, [(b, round(float((S[a].man^S[b].man).volume()),3)) for b in ("utable","crossbar","cbnut0","cbnut1","blank") if b!=a])
print("slot-hole gap", S["cbnut0"].man.min_gap(S["utable"].man,5.0))
