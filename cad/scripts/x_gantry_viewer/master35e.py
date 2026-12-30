import sys, json, base64
sys.path.insert(0, "project files")
import numpy as np, scene_rev3 as sc, trimesh
from r3_lib import to_tm
S = sc.build("plate")
src = open("project files").read()
L = src.split("\n")
i = L[2].find('{"items"'); M = json.loads(L[2][i:L[2].rfind('}') + 1])
V = np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype="<u2").reshape(-1, 3)
I = np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype="<u2")
items = sorted(M["items"], key=lambda x: x["vo"])
assert [x["vo"] for x in sorted(M["items"], key=lambda x: x["io"])] == [x["vo"] for x in items]
newV = []; newI = []; vo = 0; io = 0
changed = ("p08", "p08c", "p08d", "p10")
for it in items:
    n = it["n"]
    if n in changed:
        t = to_tm(S[n].man)
        Vu, inv = np.unique(np.round(t.vertices, 4), axis=0, return_inverse=True)
        F = inv.reshape(-1)[t.faces.reshape(-1)]
        q = np.round((Vu + 130.0) * 100.0).astype("<u2")
        assert len(Vu) < 65535
        old_bb = (V[it["vo"]:it["vo"] + it["vn"]] / 50.0)
        print(n, "old bb", np.round(old_bb.min(0), 1), np.round(old_bb.max(0), 1), "new bb", np.round(q.min(0) / 50, 1), np.round(q.max(0) / 50, 1), "vn", it["vn"], "->", len(Vu))
    else:
        q = V[it["vo"]:it["vo"] + it["vn"]]
        F = I[3 * it["io"]:3 * (it["io"] + it["tn"])]
    it["vo"] = vo; it["vn"] = len(q); it["io"] = io; it["tn"] = len(F) // 3
    newV.append(q.reshape(-1)); newI.append(np.asarray(F, dtype="<u2")); vo += len(q); io += len(F) // 3
M["items"] = sorted(M["items"], key=lambda x: [y["n"] for y in items].index(x["n"]))
# keep original item order
order = [x["n"] for x in json.loads(L[2][i:L[2].rfind('}') + 1])["items"]]
M["items"] = sorted(items, key=lambda x: order.index(x["n"]))
M["nv"] = vo; M["nt"] = io
M["wires"] = []
L[2] = L[2][:i] + json.dumps(M, separators=(",", ":")) + L[2][L[2].rfind("}") + 1:]
L[3] = L[3][:L[3].find('"') + 1] + base64.b64encode(np.concatenate(newV).astype("<u2").tobytes()).decode() + L[3][L[3].rfind('"'):]
L[4] = L[4][:L[4].find('"') + 1] + base64.b64encode(np.concatenate(newI).astype("<u2").tobytes()).decode() + L[4][L[4].rfind('"'):]
out = "\n".join(L)
open("project files", "w").write(out)
print("nv", vo, "nt", io, "bytes", len(out))
