
import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc
S = sc.build("plate")
for n in ("spool_supply","nut_lock","bolt_spool","bolthead_spool","nut_adjust","p08b","blank","wire_supply"):
    print(n, [round(float(v),1) for v in S[n].bb[0]], [round(float(v),1) for v in S[n].bb[1]])
