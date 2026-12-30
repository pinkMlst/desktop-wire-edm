import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc
from r3_lib import *
MODE = sys.argv[1] if len(sys.argv)>1 else "rot"
STATIC_Y = ["railY","p03_Y","bolts_03y","tnuts_03y","p04_Y","motY","shaftY","coupY","screwY","brgY"]
def ygroup(S):
    return [n for n,it in S.items() if not n.startswith("_") and it.grp=="y"]
def moved_names(S):
    return STATIC_Y + ygroup(S)
def tf(man, mode=MODE):
    if mode=="rot":   # 180 deg about Z through (150,170)
        return man.rotate([0,0,180]).translate([300.0,340.0,0.0])
    if mode=="mirror":  # mirror X about 150, keep Y
        return man.mirror([1,0,0]).translate([300.0,0,0])
def apply(S, mode=MODE):
    for n in moved_names(S):
        S[n].man = tf(S[n].man, mode)
    return S
