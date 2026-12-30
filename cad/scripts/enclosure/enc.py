
import sys, json, base64
sys.path.insert(0, "project files")
import numpy as np, trimesh
import enclosure37_unified as E
from r3_lib import to_tm

C = np.array([150.0, 362.2, 105.0])

def uniq(tm):
    Vu, inv = np.unique(np.round(tm.vertices, 4), axis=0, return_inverse=True)
    F = inv.reshape(-1)[tm.faces.reshape(-1)].reshape(-1, 3)
    return Vu, F

def enc_mesh(tm, extra=None):
    V, F = uniq(tm)
    Vl = V - C
    lo = np.floor(Vl.min(0) * 10) / 10 - 0.0
    hi = np.ceil(Vl.max(0) * 10) / 10
    span = np.where(hi - lo > 0, hi - lo, 1)
    q = np.round((Vl - lo) / span * 65535).clip(0, 65535).astype('<u2')
    d = {"lo": [round(float(x), 1) for x in lo], "hi": [round(float(x), 1) for x in hi], "nv": int(len(V)), "nf": int(len(F)),
         "v": base64.b64encode(q.tobytes()).decode(), "i": base64.b64encode(F.astype('<u2').reshape(-1).tobytes()).decode()}
    if extra: d.update(extra)
    return d, V, F

def enc_edges(tm, V, F):
    m = trimesh.Trimesh(V, F, process=False)
    ang = m.face_adjacency_angles
    fe = m.face_adjacency_edges[ang > np.radians(25)]
    bnd = m.edges[trimesh.grouping.group_rows(m.edges_sorted, require_count=1)]
    edges = np.vstack([fe, bnd]) if len(bnd) else fe
    Vl = V - C
    lo = np.floor(Vl.min(0) * 10) / 10
    hi = np.ceil(Vl.max(0) * 10) / 10
    span = np.where(hi - lo > 0, hi - lo, 1)
    q = np.round((Vl - lo) / span * 65535).clip(0, 65535).astype('<u2')
    return {"lo": [round(float(x), 1) for x in lo], "hi": [round(float(x), 1) for x in hi],
            "v": base64.b64encode(q.tobytes()).decode(), "i": base64.b64encode(edges.astype('<u2').reshape(-1).tobytes()).decode()}

lid = trimesh.load(E.OUTD + "r3_17b_unified_enclosure_lid_x1.stl")
out = {}
d, V, F = enc_mesh(lid)
out["lid"] = d
out["lid_edges"] = enc_edges(lid, V, F)
for n, (m, c, l) in E.busbar_hardware(10.0, 4).items():
    dd, _, _ = enc_mesh(to_tm(m), {"c": c, "grp": "bus"})
    out[n] = dd
json.dump(out, open("project files", "w"))
for k, v in out.items():
    print(k, v["lo"], v["hi"], v.get("nv"), v.get("nf"), len(v["v"]), len(v["i"]))

# compare edge count style with live old
s=open('project files').read()
j=s[s.index('const MESH'):]; j=j[j.index('=')+1:]
M,_=json.JSONDecoder().raw_decode(j.strip())
print('old lid_edges idx', len(base64.b64decode(M['lid_edges']['i']))//2, 'new', len(base64.b64decode(out['lid_edges']['i']))//2)
print('old lid lo hi', M['lid']['lo'], M['lid']['hi'])
