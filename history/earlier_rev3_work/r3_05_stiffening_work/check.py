import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm
from importlib.machinery import SourceFileLoader
sc = S.build()
old = SourceFileLoader("bold", "project files").load_module()
old05 = old.build_05().mirror([1,0,0]).translate([300.0,0,0])
new05 = sc["p05"].man
print("scene p05 vol", round(new05.volume()/1000,3), "old", round(old05.volume()/1000,3), "added", round((new05-old05).volume()/1000,3), "removed", round((old05-new05).volume()/1000,4))
print("scene keys sample", [k for k in sc if not k.startswith("_")][:400].__len__())
print("static overlaps new vs old:")
for n in ["tank_rim","screwY","p05b","carY","nutY_flange","utable","p07"]:
    if n not in sc: print("  missing", n); continue
    print("  ", n, "new", round((new05 ^ sc[n].man).volume(),4), "old", round((old05 ^ sc[n].man).volume(),4))
# any static overlap with anything at nominal
print("nominal overlaps with any part (new, old):")
for n in sc:
    if n.startswith("_") or n=="p05": continue
    vn=(new05 ^ sc[n].man).volume(); vo=(old05 ^ sc[n].man).volume()
    if vn>1e-6 or vo>1e-6: print("  ", n, round(vn,3), round(vo,3), sc[n].label)
