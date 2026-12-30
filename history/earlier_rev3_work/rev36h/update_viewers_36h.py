import json, re, base64
import numpy as np, trimesh, sys
sys.path.insert(0, "project files")
import r3_lib as L, scene_rev3 as S

R = "project files"
sc = S.build(variant="plate")
tm = L.to_tm(sc["p08d"].man)
Vu, inv = np.unique(np.round(tm.vertices, 4), axis=0, return_inverse=True)
F = inv.reshape(-1)[tm.faces.reshape(-1)].reshape(-1, 3)
print("p08d display", len(Vu), len(F))

def rebuild(items, V, I, key, qfun, index_is_count):
    newV=[]; newI=[]; vo=0; io=0
    order = sorted(range(len(items)), key=lambda i: items[i]["vo"])
    replaced=[]
    for i in order:
        it = items[i]
        name = it[key]
        if name == "p08d":
            Pi, Fi = Vu, F
            q = qfun(Pi)
            replaced.append(name)
        else:
            Pi = V[it["vo"]:it["vo"]+it["vn"]]
            nidx = it["tn"] if index_is_count else 3*it["tn"]
            Fi = I[it["io"] if index_is_count else 3*it["io"]: (it["io"]+nidx) if index_is_count else 3*(it["io"]+it["tn"])].reshape(-1,3)
            q = Pi
        assert len(Fi)==0 or Fi.max() < len(Pi)
        it["vo"]=vo; it["vn"]=len(Pi); it["io"]=io
        it["tn"] = int(Fi.size) if index_is_count else int(len(Fi))
        if "bb" in it and name == "p08d":
            it["bb"] = [np.round(Pi.min(0),2).tolist(), np.round(Pi.max(0),2).tolist()]
        newV.append(np.asarray(q).astype("<u2").reshape(-1))
        newI.append(Fi.astype("<u2").reshape(-1))
        vo += len(Pi); io += it["tn"]
    return np.concatenate(newV), np.concatenate(newI), vo, io, replaced

def do_xg(src, dst):
    t = open(src).read()
    m = re.search(r'const ITEMS(?:: any\[\])? = (\[.*?\]);', t, flags=re.S)
    items = json.loads(m.group(1))
    V = np.frombuffer(base64.b64decode(re.search(r'const V64 = "([^"]*)";', t).group(1)), dtype="<u2").reshape(-1,3)
    I = np.frombuffer(base64.b64decode(re.search(r'const I64 = "([^"]*)";', t).group(1)), dtype="<u2")
    nv, ni, vo, io, rep = rebuild(items, V, I, "id", lambda p: np.clip(np.round(p/0.02),0,65535), True)
    t = t[:m.start(1)] + json.dumps(items, separators=(",", ":")) + t[m.end(1):]
    t = re.sub(r'const V64 = "[^"]*";', lambda _: 'const V64 = "%s";' % base64.b64encode(nv.astype("<u2").tobytes()).decode(), t, count=1)
    t = re.sub(r'const I64 = "[^"]*";', lambda _: 'const I64 = "%s";' % base64.b64encode(ni.astype("<u2").tobytes()).decode(), t, count=1)
    t = t.replace(
        "Rev 3.6g: seamless 3-sided nose arch, unstepped tapered arm, matched 08c + press-fit MK8 boss, lowered r3_10 (-14 mm) + 3rd M3 screw",
        "Rev 3.6h: r3_08d straight plan taper from the nose to the rear flange, no shoulder step and no left motor-notch jog"
    )
    open(dst,"w").write(t)
    print(dst, len(t), "replaced", rep)

def do_master(src, dst):
    Lns = open(src).read().split("\n")
    k = Lns[2].find('{"items"')
    pre = Lns[2][:k]
    end = Lns[2].rfind("}") + 1
    M = json.loads(Lns[2][k:end])
    tail = Lns[2][end:]
    V = np.frombuffer(base64.b64decode(Lns[3].split('"')[1]), dtype="<u2").reshape(-1,3)
    I = np.frombuffer(base64.b64decode(Lns[4].split('"')[1]), dtype="<u2")
    def qfun(p):
        q = np.round((p + 130.0) * 100.0)
        assert q.min() >= 0 and q.max() <= 65535
        return q
    nv, ni, vo, io, rep = rebuild(M["items"], V, I, "n", qfun, False)
    M["nv"] = vo; M["nt"] = io
    assert M["wires"] == []
    Lns[2] = pre + json.dumps(M, separators=(",", ":")) + tail
    Lns[3] = Lns[3].split('"')[0] + '"' + base64.b64encode(nv.astype("<u2").tobytes()).decode() + '";'
    Lns[4] = Lns[4].split('"')[0] + '"' + base64.b64encode(ni.astype("<u2").tobytes()).decode() + '";'
    out = "\n".join(Lns)
    open(dst,"w").write(out)
    print(dst, len(out), "wires", M["wires"], "replaced", rep)

do_xg(R+"_rev36h/xg_live.tsx", R+"_rev36h/xg_rev36h.tsx")
do_xg(R+"wire_edm_rev35_x_gantry_viewer.html", R+"wire_edm_rev35_x_gantry_viewer.html")
do_master(R+"_rev36h/master_live.tsx", R+"_rev36h/master_rev36h.tsx")
