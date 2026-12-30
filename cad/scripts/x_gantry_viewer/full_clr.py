import sys, numpy as np
sys.path.insert(0, "project files")
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
S = sc.build("plate")
alln = [n for n in S if not n.startswith("_")]
print("scene items", len(alln))
def chk(label, man, skip=()):
    ov = []; near = []
    for n in alln:
        if n in skip or n == label: continue
        v = (man ^ S[n].man).volume()
        if v > 0.001: ov.append((n, round(v, 2))); continue
        g = man.min_gap(S[n].man, 2.0)
        if g < 2.0: near.append((n, round(g, 2)))
    print("==", label, "overlaps:", ov, " gaps<2:", near)
for a in ("p08", "p08c", "p08d", "p10"):
    chk(a, S[a].man)
hw = {}
for i, xx in enumerate(B.TK_MOUNT_X):
    hw["mnt_bolt%d" % i] = cyl_y(3.0, 284.5, 304.5, xx, B.TK_MOUNT_Z) + cyl_y(5.5, 281.5, 284.5, xx, B.TK_MOUNT_Z)
    hw["mnt_nut%d" % i] = cyl_y(6.27, 300.0, 302.4, xx, B.TK_MOUNT_Z, 6)
for k, m in hw.items():
    chk(k, m, skip=())
# nozzle guide removed: check nothing depended; wire path through 08c
wc = S["wire_cut"].man; ws = S["wire_sup_carr"].man
print("wire_cut vs p08c overlap", round((wc ^ S["p08c"].man).volume(), 3), "supply vs p08c", round((ws ^ S["p08c"].man).volume(), 3))
print("nozzle_power vs p08c overlap", round((S["nozzle_power"].man ^ S["p08c"].man).volume(), 3))
