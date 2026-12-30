import sys, json, base64, re
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as sc
from r3_lib import *
S = sc.build("plate")
R = "project files"

# ---------- XG page + offline HTML ----------
src = open(R + "_archive/xgantry_page_rev36_pre_rev36b.tsx").read()
L = src.split("\n")
assert L[2].startswith("const ITEMS: any[] = ")
items = json.loads(L[2][len("const ITEMS: any[] = "):].rstrip(";"))
V = np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype="<u2").reshape(-1, 3)
I = np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype="<u2")
Q = 0.02
order = sorted(range(len(items)), key=lambda i: items[i]["vo"])
newV=[]; newI=[]; vo=0; io=0
for i in order:
    it = items[i]
    if it["id"] in ("p08c", "p08d"):
        t = to_tm(S[it["id"]].man)
        Vu, inv = np.unique(np.round(t.vertices, 4), axis=0, return_inverse=True)
        F = inv.reshape(-1)[t.faces.reshape(-1)]
        q = np.clip(np.round(Vu / Q), 0, 65535).astype("<u2")
        it["bb"] = [np.round(Vu.min(0), 2).tolist(), np.round(Vu.max(0), 2).tolist()]
        print("XG updated", it["id"], it["bb"])
    else:
        q = V[it["vo"]:it["vo"] + it["vn"]]
        F = I[3 * it["io"]:3 * (it["io"] + it["tn"])]
    it["vo"]=vo; it["vn"]=len(q); it["io"]=io; it["tn"]=len(F)//3
    newV.append(np.asarray(q).reshape(-1)); newI.append(np.asarray(F, dtype="<u2").reshape(-1))
    vo += len(q); io += len(F)//3
items_json = json.dumps(items, separators=(",", ":"))
v64 = base64.b64encode(np.concatenate(newV).astype("<u2").tobytes()).decode()
i64 = base64.b64encode(np.concatenate(newI).astype("<u2").tobytes()).decode()
L[2] = f"const ITEMS: any[] = {items_json};"
L[3] = L[3][:L[3].find('"')+1] + v64 + L[3][L[3].rfind('"'):]
L[4] = L[4][:L[4].find('"')+1] + i64 + L[4][L[4].rfind('"'):]
out = "\n".join(L).replace("Rev 3.6", "Rev 3.6b")
open(R + "_rev36b/xg_rev36b.tsx", "w").write(out)
print("wrote xg_rev36b.tsx", len(out))

h = open(R + "wire_edm_rev35_x_gantry_viewer.html").read()
h2 = re.sub(r"const ITEMS = [.*?];", lambda _: f"const ITEMS = {items_json};", h, count=1, flags=re.S)
h2 = re.sub(r'const V64 = "[^"]*";', lambda _: f'const V64 = "{v64}";', h2, count=1)
h2 = re.sub(r'const I64 = "[^"]*";', lambda _: f'const I64 = "{i64}";', h2, count=1)
assert h2 != h
h2 = h2.replace("Rev 3.6", "Rev 3.6b")
open(R + "wire_edm_rev35_x_gantry_viewer.html", "w").write(h2)
print("updated offline html", len(h2))

# ---------- Master ----------
m = open(R + "_archive/master_page_rev36_pre_rev36b.tsx").read()
L = m.split("\n")
idx = L[2].find('{"items"')
META = json.loads(L[2][idx:L[2].rfind("}") + 1])
V = np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype="<u2").reshape(-1, 3)
I = np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype="<u2")
order = sorted(range(len(META["items"])), key=lambda i: META["items"][i]["vo"])
newV=[]; newI=[]; vo=0; io=0
for i in order:
    it = META["items"][i]
    n = it["n"]
    if n in ("p08c", "p08d"):
        t = to_tm(S[n].man)
        Vu, inv = np.unique(np.round(t.vertices, 4), axis=0, return_inverse=True)
        F = inv.reshape(-1)[t.faces.reshape(-1)]
        q = np.round((Vu + 130.0) * 100.0).astype("<u2")
        print("Master updated", n)
    else:
        q = V[it["vo"]:it["vo"] + it["vn"]]
        F = I[3 * it["io"]:3 * (it["io"] + it["tn"])]
    it["vo"]=vo; it["vn"]=len(q); it["io"]=io; it["tn"]=len(F)//3
    newV.append(np.asarray(q).reshape(-1)); newI.append(np.asarray(F, dtype="<u2").reshape(-1))
    vo += len(q); io += len(F)//3
META["nv"] = vo; META["nt"] = io
META["wires"] = []
L[2] = L[2][:idx] + json.dumps(META, separators=(",", ":")) + L[2][L[2].rfind("}") + 1:]
L[3] = L[3][:L[3].find('"')+1] + base64.b64encode(np.concatenate(newV).astype("<u2").tobytes()).decode() + L[3][L[3].rfind('"'):]
L[4] = L[4][:L[4].find('"')+1] + base64.b64encode(np.concatenate(newI).astype("<u2").tobytes()).decode() + L[4][L[4].rfind('"'):]
out = "\n".join(L)
open(R + "_rev36b/master_rev36b.tsx", "w").write(out)
print("wrote master_rev36b.tsx", len(META["items"]), "items, wires =", META["wires"])
