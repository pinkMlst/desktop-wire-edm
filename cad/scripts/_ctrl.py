
import sys; sys.path.insert(0,"project files")
import scene_rev3 as sc, audit_rev3 as au
from r3_lib import *
S = sc.build("plate")
# control: bogus box in the F1-F2 run corridor and one inside the new column/gusset joint
class It: pass
import copy
b = copy.copy(S["col_L"]); b.man = box(200, 210, 300, 320, 170, 190); b.bb = np.array([[200,300,170],[210,320,190]], float); b.name="BOGUS"; b.grp=""; b.kind="print"
S["BOGUS"] = b
g = copy.copy(S["col_R"]); g.man = box(225, 235, 338, 345, 60, 70); g.bb = np.array([[225,338,60],[235,345,70]], float); g.name="BOGUS2"; g.grp=""; g.kind="print"
S["BOGUS2"] = g
bad = au.run(S, [(XC, YT_NOM), (210.0, 100.0)])
print({k: v for k, v in bad.items() if "BOGUS" in k[0] or "BOGUS" in k[1]})
